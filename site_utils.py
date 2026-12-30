import re
from collections import defaultdict
from markupsafe import escape


def bold_lab_authors(authors, members):
	"""Return HTML-escaped author string with DAVIAN members' names wrapped in <strong>.

	Matching is case-insensitive (so e.g. "JINTAE PARK" is still recognized) but the
	author's original casing is preserved in the output."""
	if not authors:
		return ""
	text = str(escape(authors))
	# Longest names first so e.g. "Jaegul Choo" is matched before any shorter overlap.
	for name in sorted({m for m in members if m and m.strip()}, key=len, reverse=True):
		esc_name = str(escape(name))
		# Hyphen-insensitive matching: allow an optional hyphen between adjacent letters
		# and treat spaces as space-or-hyphen, so a profile "Minje Choi" also matches
		# "Min-Je Choi" in the author string (and vice-versa).
		pattern = re.sub(r"(?<=\w)(?=\w)", "-?", re.escape(esc_name)).replace(r"\ ", r"[\s\-]+")
		text = re.sub(
			r"(?<![\w])" + pattern + r"(?![\w])",
			lambda m: f"<strong>{m.group(0)}</strong>",
			text,
			flags=re.IGNORECASE,
		)
	return text


def clean_authors(authors):
	"""Normalize an author string for display.

	Returns (names, has_equal):
	  - strips a trailing "(*: equal contribution[s])" note (the asterisks on the
	    names themselves are kept, so equal contribution stays marked in the list),
	  - removes stray whitespace before commas ("Jung ," -> "Jung,"),
	  - collapses double spaces and trims dangling separators.
	`has_equal` is True when the note was present, so the caller can surface a
	single "* Equal contribution" mark instead of the inline parenthetical."""
	if not authors:
		return "", False
	s = str(authors)
	has_equal = False
	m = re.search(r"\(\s*\*+\s*[:：]?\s*equal\s+contribution[s]?\s*\)", s, re.IGNORECASE)
	if m:
		has_equal = True
		s = (s[:m.start()] + s[m.end():])
	s = re.sub(r"\s+,", ",", s)          # no space before a comma
	s = re.sub(r"\s{2,}", " ", s)        # collapse doubled spaces
	s = s.strip().strip(",").strip()
	# Any leftover asterisk on a name also means equal contribution, even when the
	# explanatory "(*: equal contribution)" note wasn't spelled out.
	if "*" in s:
		has_equal = True
	return s, has_equal


# Map each venue to a research-area category (drives the venue-pill color on the
# publication page). Unlisted venues fall back to "other".
VENUE_CATEGORY = {
	# Computer Vision
	"CVPR": "vision", "ICCV": "vision", "ECCV": "vision", "BMVC": "vision",
	"WACV": "vision", "3DV": "vision", "ICIP": "vision", "ICPR": "vision", "MM": "vision",
	# NLP & Speech
	"ACL": "nlp", "EMNLP": "nlp", "NAACL": "nlp", "EACL": "nlp", "COLING": "nlp",
	"ACL-IJCNLP": "nlp", "IJCNLP-AACL": "nlp", "LREC": "nlp", "COLM": "nlp",
	"InterSpeech": "nlp", "ICASSP": "nlp",
	# Machine Learning & general AI
	"NeurIPS": "ml", "ICLR": "ml", "ICML": "ml", "ACML": "ml", "UAI": "ml",
	"ECML/PKDD": "ml", "AAAI": "ml", "IJCAI": "ml",
	# Reinforcement Learning & Robotics (merged)
	"RLC": "rl",
	"ICRA": "rl", "IROS": "rl", "RSS": "rl", "CoRL": "rl",
	# Data Mining / Information Retrieval / Web
	"KDD": "data", "WWW": "data", "WSDM": "data", "CIKM": "data", "ICDM": "data",
	"SDM": "data", "PAKDD": "data", "SIGIR": "data", "SIGSPATIAL": "data", "ICDE": "data",
	"TKDD": "data", "DMKD": "data", "KAIS": "data", "ICWSM": "data",
	# Visualization / HCI / Graphics
	"TVCG": "vis", "VAST": "vis", "VDA": "vis", "EuroVis": "vis", "CHI": "vis",
	"CSCW": "vis", "VDS": "vis", "CGF": "vis", "CG&A": "vis",
	# Medical / Bio
	"MICCAI": "medical", "BIBM": "medical", "MLHC": "medical", "JBI": "medical", "JMIR": "medical",
}


def venue_category(venue):
	return VENUE_CATEGORY.get(venue, "other")


# Year Prof. Jaegul Choo started as a professor and founded DAVIAN. The publication
# overview (headline tiles + category bar) is scoped to this era so the numbers reflect
# the lab rather than his earlier grad-student/postdoc work.
LAB_START_YEAR = 2016


# (key, label, color) for each research-area category — drives the stats bar + legend.
CATEGORY_INFO = [
	("vision",   "Vision",       "#3b5bdb"),
	("nlp",      "NLP / Speech", "#099268"),
	("ml",       "ML / AI",      "#6741d9"),
	("rl",       "RL & Robotics", "#e8590c"),
	("data",     "Data Mining",  "#0c8599"),
	("vis",      "Vis / HCI",    "#a61e4d"),
	("medical",  "Medical",      "#e64980"),
	("other",    "Other",        "#868e96"),
]


# Research-page themes (ordered). `name` must match Publication.research_theme for the
# featured papers. `slug` is the detail-page URL. `tagline` shows on the landing topic
# card; `overview` is the paragraph on the topic's detail page. `hero_pid` picks which
# paper's teaser represents the topic on the landing page.
# Research topics (9), ordered by recency-weighted citation impact. `name` matches
# Publication.research_theme; `slug` is the detail-page URL. Topics were selected by
# clustering all publications and ranking by recency-weighted citations (Interpretability
# is always featured). `hero_pid` picks the teaser shown on the landing card.
RESEARCH_THEMES = [
	{
		"name": "Generative Models & Diffusion",
		"slug": "generative",
		"tagline": "Image, video, and content generation with diffusion and adversarial models.",
		"hero_pid": 201,
		"overview": "A core strength of the lab: controllable image and video generation, editing, and "
			"translation. From StarGAN's multi-domain image translation and high-resolution virtual "
			"try-on (VITON-HD) to modern diffusion methods for 360° generation, video control, and "
			"structure-aware synthesis, we push both the fidelity and the controllability of generative models.",
	},
	{
		"name": "Time-Series & Data Mining",
		"slug": "timeseries",
		"tagline": "Forecasting, anomaly detection, graphs, and recommendation over temporal and relational data.",
		"hero_pid": 0,
		"overview": "We build robust learning for temporal and relational data — reversible normalization "
			"for accurate forecasting (RevIN), LLM-based and deep anomaly detection, graph learning, and "
			"recommendation — with an emphasis on staying reliable under distribution shift and noise.",
	},
	{
		"name": "Data Visualization & Visual Analytics",
		"slug": "visualization",
		"tagline": "Interactive visual analytics and interpretable interfaces for data and models.",
		"hero_pid": 0,
		"overview": "The lab's founding strength: human-in-the-loop visual analytics. We build interactive "
			"systems for topic modeling, explainable deep learning, and healthcare data exploration "
			"(UTOPIAN, RetainVis), bridging machine learning with human interpretation and decision-making.",
	},
	{
		"name": "Trustworthy & Interpretable AI",
		"slug": "interpretability",
		"tagline": "Interpretability, fairness, robustness, and debiasing for reliable models.",
		"hero_pid": 188,
		"overview": "We make models understandable and trustworthy — extracting human-interpretable "
			"concepts with sparse autoencoders, debiasing representations and generative models, "
			"characterizing dataset bias, and improving robustness and domain generalization so models "
			"behave reliably beyond their training distribution.",
	},
	{
		"name": "Visual Recognition & 3D",
		"slug": "recognition",
		"tagline": "Recognition, segmentation, and 3D perception — avatars, rendering, and robust vision.",
		"hero_pid": 0,
		"overview": "We study core visual understanding — semantic segmentation, detection, and "
			"classification with an emphasis on robustness and domain generalization (RobustNet) — "
			"alongside 3D perception and neural rendering, including drivable Gaussian head avatars and "
			"real-world head swapping.",
	},
	{
		"name": "Large Language Models & NLP",
		"slug": "nlp",
		"tagline": "LLMs and language technology: translation, dialogue, agents, and multimodal understanding.",
		"hero_pid": 198,
		"overview": "We build efficient, trustworthy language models and agents — structure-aware "
			"document-editing agents, entity-level machine unlearning, annotation-free in-context "
			"translation, and dialogue systems — together with vision-language models for captioning and "
			"cultural understanding.",
	},
	{
		"name": "Efficient & Adaptation Methods",
		"slug": "efficient",
		"tagline": "Parameter-efficient fine-tuning, distillation, and model compression.",
		"hero_pid": 0,
		"overview": "We make large models practical — parameter-efficient fine-tuning (LoRA variants), "
			"knowledge distillation, pruning and quantization, and transfer, meta, and continual learning "
			"that adapt foundation models to new domains at a fraction of the training cost.",
	},
	{
		"name": "Medical & Healthcare AI",
		"slug": "medical",
		"tagline": "Machine learning for medical imaging and clinical data.",
		"hero_pid": 0,
		"overview": "We apply and adapt modern machine learning to healthcare — medical image analysis, "
			"keypoint and anatomy estimation, and clinical and biomedical data — with attention to "
			"reliability and the practical constraints of real clinical settings.",
	},
	{
		"name": "Reinforcement Learning & Robotics",
		"slug": "rl",
		"tagline": "Scalable reinforcement learning and vision-language-action models for control.",
		"hero_pid": 238,
		"overview": "We scale reinforcement learning and connect it to embodied control — architectural "
			"and normalization advances that let deep RL scale with compute (SimBa), and "
			"vision-language-action models that guide robot manipulation through action-coherence and "
			"metric 3D trajectory prediction.",
	},
]

_CUR_YEAR = 2026
_DECAY = 0.85			# per-year recency weight for representative ranking

# A publication may belong to several themes; store them ';'-separated in
# Publication.research_theme. Short labels are used for the tag chips on publication cards.
THEME_DELIM = ";"
_THEME_SHORT = {
	"Generative Models & Diffusion": "Generative Models",
	"Time-Series & Data Mining": "Time-Series",
	"Data Visualization & Visual Analytics": "Visualization",
	"Trustworthy & Interpretable AI": "Interpretability",
	"Visual Recognition & 3D": "Recognition & 3D",
	"Large Language Models & NLP": "LLM & NLP",
	"Efficient & Adaptation Methods": "Efficient Methods",
	"Medical & Healthcare AI": "Medical AI",
	"Reinforcement Learning & Robotics": "RL & Robotics",
}


def theme_names(theme_str):
	"""Split a possibly multi-valued research_theme into individual theme names.
	A name may be hierarchical, "Parent : Child" (see TOPIC_HIER_DELIM)."""
	if not theme_str:
		return []
	return [t.strip() for t in theme_str.split(THEME_DELIM) if t.strip()]


# Topics may be hierarchical: "Parent : Child", where Parent is one of the featured
# RESEARCH_THEMES. The landing page and topic buckets roll children up to their parent;
# the publication filter groups children under the parent and lets you pick either.
TOPIC_HIER_DELIM = " : "
# Catch-all for papers that don't fit any featured theme (untagged, or tagged with a
# non-featured topic). Filterable, but never shown as a card on the fixed landing page.
OTHER_TOPIC = "Etc"


def _featured_names():
	return {t["name"] for t in RESEARCH_THEMES}


def topic_parent(name):
	"""Parent of a (possibly hierarchical) topic name: 'Gen : Try-On' -> 'Gen'."""
	return name.split(TOPIC_HIER_DELIM, 1)[0].strip() if name else name


def topic_child(name):
	"""Child part of a hierarchical topic name, or None for a top-level topic."""
	parts = (name or "").split(TOPIC_HIER_DELIM, 1)
	return parts[1].strip() if len(parts) == 2 else None


def topics_for_filter(theme_str):
	"""All topic tokens a card should match on: every assigned name, each name's parent
	(so a parent filter also matches its children), and the Etc catch-all when the paper
	has no featured-theme parent. Order-preserving, deduped."""
	featured = _featured_names()
	names = []
	has_featured = False
	for n in theme_names(theme_str):
		names.append(n)
		p = topic_parent(n)
		if p in featured:
			has_featured = True
			if p != n:
				names.append(p)
		else:
			names.append(OTHER_TOPIC)		# non-featured topic rolls up to Etc
	if not has_featured:
		names.append(OTHER_TOPIC)			# untagged, or only non-featured topics
	return list(dict.fromkeys(names))


def theme_tags(theme_str):
	"""Map a research_theme string to display tags [{slug, label}], one per theme.
	Known (featured) themes link to their /research/<slug> detail page; any extra topic
	beyond the fixed set renders as a plain, non-linked chip (still taggable/filterable,
	but it does not add a card to the research landing page)."""
	out = []
	for name in theme_names(theme_str):
		parent, child = topic_parent(name), topic_child(name)
		t = next((x for x in RESEARCH_THEMES if x["name"] == parent), None)
		# subtopic chips link to their parent's detail page; label is the finer child name
		out.append({
			"slug": t["slug"] if t else None,
			"label": child if child else _THEME_SHORT.get(parent, parent),
		})
	return out


def publication_topic_options(pub_items):
	"""Grouped topic list for the publication-page filter. One group per featured theme
	(in canonical order) that is assigned, each carrying any assigned subtopics as
	children, plus a trailing Etc group for everything that doesn't fit a featured theme.
	Group `value` matches the parent (also matches its children via topics_for_filter);
	child `value` is the full 'Parent : Child' name."""
	featured = _featured_names()
	assigned = set()
	for p in pub_items:
		assigned.update(theme_names(getattr(p, "research_theme", None)))

	def children_of(parent):
		kids = sorted(n for n in assigned if topic_parent(n) == parent and topic_child(n))
		return [{"value": n, "label": topic_child(n)} for n in kids]

	groups = []
	for t in RESEARCH_THEMES:
		if t["name"] in {topic_parent(n) for n in assigned}:
			groups.append({"value": t["name"], "label": _THEME_SHORT.get(t["name"], t["name"]),
						   "children": children_of(t["name"])})

	# Etc catch-all: always offered, so untagged / non-featured papers are findable.
	# Any assigned non-featured topics become its children.
	etc_children = sorted(n for n in assigned if topic_parent(n) not in featured)
	groups.append({"value": OTHER_TOPIC, "label": OTHER_TOPIC,
				   "children": [{"value": n, "label": n} for n in etc_children]})
	return groups


def _rep_score(p):
	"""Recency-weighted impact: citations discounted by age, with a small recency floor
	so strong recent papers aren't buried under older highly-cited ones."""
	year = p.year or _CUR_YEAR
	age = max(0, _CUR_YEAR - year)
	return (p.citation_count or 0) / (age + 1.0) + 0.5 * max(0, year - 2015)


def _papers_by_theme(pub_items):
	by_theme = defaultdict(list)
	for p in pub_items:
		# roll each (possibly hierarchical) tag up to its parent, deduped per paper so a
		# paper tagged with two subtopics of the same theme isn't counted twice
		parents = list(dict.fromkeys(topic_parent(n) for n in theme_names(getattr(p, "research_theme", None))))
		for parent in parents:
			by_theme[parent].append(p)
	for papers in by_theme.values():
		papers.sort(key=_rep_score, reverse=True)		# most representative first
	return by_theme


def build_research_topics(pub_items):
	"""Landing page: one entry per topic with a representative teaser image, total paper
	count, and total citations."""
	by_theme = _papers_by_theme(pub_items)
	topics = []
	for t in RESEARCH_THEMES:
		papers = by_theme.get(t["name"], [])
		if not papers:
			continue
		hero = next((p.img_filename for p in papers
					 if p.pid == t.get("hero_pid") and p.img_filename), None)
		if not hero:
			hero = next((p.img_filename for p in papers if p.img_filename), None)
		# recency signals so the most active topics sort to the top
		recent = sum(1 for p in papers if (p.year or 0) >= _CUR_YEAR - 1)   # papers in last 2 years
		mean_year = sum(p.year or 0 for p in papers) / len(papers)
		topics.append({**t, "count": len(papers), "image": hero,
					   "citations": sum(p.citation_count or 0 for p in papers),
					   "_recent": recent, "_mean_year": mean_year})
	# Order the landing cards by recency (recent, active topics in the upper rows).
	topics.sort(key=lambda d: (d["_recent"], d["_mean_year"]), reverse=True)
	return topics


def get_research_theme(pub_items, slug, featured=5):
	"""Detail page: topic metadata + the top `featured` representative papers, plus the
	total paper/citation counts. Returns None for an unknown/empty topic."""
	t = next((x for x in RESEARCH_THEMES if x["slug"] == slug), None)
	if not t:
		return None
	papers = _papers_by_theme(pub_items).get(t["name"], [])
	if not papers:
		return None
	# Featured papers must have a teaser image; take the top `featured` by representativeness.
	with_img = [p for p in papers if p.img_filename]
	return {**t,
			"count": len(papers),
			"citations": sum(p.citation_count or 0 for p in papers),
			"papers": with_img[:featured]}


def build_publication_stats(pub_items):
	"""Compute headline numbers + per-category breakdown for the publication overview.

	Scoped to the DAVIAN era (year >= LAB_START_YEAR) so the tiles reflect the lab's
	output since Prof. Choo became a professor, not his earlier publications."""
	lab_items = [p for p in pub_items if p.year and p.year >= LAB_START_YEAR]
	years = [p.year for p in lab_items]
	max_year = max(years) if years else None

	cat_counts = defaultdict(int)
	for p in lab_items:
		if p.venue:
			cat_counts[venue_category(p.venue)] += 1

	total_categorized = sum(cat_counts.values()) or 1
	categories = [
		{
			"key": key, "label": label, "color": color,
			"count": cat_counts.get(key, 0),
			"pct": round(cat_counts.get(key, 0) * 100.0 / total_categorized, 1),
		}
		for key, label, color in CATEGORY_INFO if cat_counts.get(key, 0) > 0
	]

	return {
		"total": len(lab_items),
		"this_year": sum(1 for p in lab_items if p.year == max_year) if max_year else 0,
		"this_year_label": max_year,
		"num_venues": len({p.venue for p in lab_items if p.venue}),
		"total_citations": sum(p.citation_count or 0 for p in lab_items),
		"awards": sum(1 for p in lab_items if p.award),
		"since": LAB_START_YEAR if lab_items else None,
		"categories": categories,
	}


def get_venue_fullname(venue):
	venue_fullname_dict = {
		# Conferences
		"CVPR": "IEEE International Conference on Computer Vision and Pattern Recognition",
		"ICCV": "International Conference on Computer Vision",
		"ECCV": "European Conference on Computer Vision",
		"BMVC": "British Machine Vision Conference",
		"NeurIPS": "Conference on Neural Information Processing Systems",
		"ICLR": "International Conference on Learning Representations",
		"ICML": "International Conference on Machine Learning",
		"ACML": "Asian Conference on Machine Learning",
		"IJCAI": "International Joint Conference on Artificial Intelligence",
		"AAAI": "AAAI Conference on Artificial Intelligence",
		"EMNLP": "Conference on Empirical Methods in Natural Language Processing",
		"EACL": "Conference of the European Chapter of the Association for Computational Linguistics",
		"ACL-IJCNLP": "Joint Conference of the Annual Meeting of the Association for Computational Linguistics and the International Joint Conference on Natural Language Processing",
		"ACL": "Annual Meeting of the Association for Computational Linguistics",
		"NAACL": "Annual Conference of the North American Chapter of the Association for Computational Linguistics",
		"KDD": "ACM SIGKDD International Conference on Knowledge Discovery and Data Mining",
		"WWW": "International World Wide Web Conference",
		"ICPR": "International Conference on Pattern Recognition",
		"ICWSM": "International AAAI Conference on Web and Social Media",
		"WSDM": "ACM International Conference on Web Search and Data Mining",
		"CIKM": "ACM International Conference on Information and Knowledge Management",
		"CSCW": "ACM Conference on Computer-Supported Cooperative Work and Social Computing",
		"TKDD": "ACM Transactions on Knowledge Discovery from Data",
		"ICASSP": "IEEE International Conference on Acoustics, Speech and Signal Processing",
		"ICDM": "IEEE International Conference on Data Mining",
		"ICDE": "IEEE International Conference on Data Engineering",
		"ICIP": "IEEE International Conference on Image Processing",
		"TVCG": "IEEE Transactions on Visualization and Computer Graphics",
		"VAST": "IEEE Conference on Visual Analytics Science and Technology",
		"VDA": "Visualization and Data Analysis",
		"SDM": "SIAM International Conference on Data Mining",
		"CHI": "ACM CHI Conference on Human Factors in Computing Systems",
		"MLHC": "Machine Learning for Healthcare",
		"EuroVis": "EG/VGTC Conference on Visualization",
		"BIBM": "IEEE International Conference on Bioinformatics and Biomedicine",
		"PAKDD": "Pacific-Asia Conference on Knowledge Discovery and Data Mining",
		"SIGIR": "International ACM SIGIR Conference on Research and Development in Information Retrieval",
		"CoG": "IEEE Conference on Games",
		"MICCAI": "International Conference on Medical Image Computing and Computer Assisted Intervention",
		"MM": "ACM International Conference on Multimedia",
		"COLING": "International Conference on Computational Linguistics",
		"WACV": "Winter Conference on Applications of Computer Vision",
		"ECML/PKDD": "European Conference on Machine Learning and Principles and Practice of Knowledge Discovery in Databases",
		"UAI": "Conference on Uncertainty in Artificial Intelligence",
		"SIGSPATIAL": "ACM SIGSPATIAL International Conference on Advances in Geographic Information Systems",
		"IJCNLP-AACL": "International Joint Conference on Natural Language Processing and the Conference of the Asia-Pacific Chapter of the Association for Computational Linguistics",
		"VDS": "Visualization in Data Science",
		"COLM": "Conference on Language Modeling",
                "3DV": "International Conference on 3D Vision",
                "ICRA": "IEEE International Conference on Robotics & Automation",
                "IROS": "IEEE/RSJ International Conference on Intelligent Robots and Systems",
                "LREC": "Language Resources and Evaluation Conference",
                "RSS": "Robotics Science and Systems",
                "CoRL": "Conference on Robot Learning",
                "RLC": "Reinforcement Learning Conference",
                "InterSpeech": "Conference of the International Speech Communication Association",
		# Journals
		"CGF": "Computer Graphics Forum",
		"CG&A": "IEEE Computer Graphics and Applications",
		"DMKD": "Data Mining and Knowledge Discovery",
		"JBI": "Journal of Biomedical Informatics",
		"JMIR": "Journal of Medical Internet Research ",
		"KAIS": "Knowledge and Information Systems",
	}
	return venue_fullname_dict.get(venue, "")


def build_publication_dict(pub_items):
	pubdict_by_year = defaultdict(list)
	
	# Append to corresponding year list in dict
	for pub in pub_items:
		pubdict_by_year[pub.year].append(pub)
	
	# Sort each year list by uid (first by character 'C'/'J'/'W', then by number)
	for year in pubdict_by_year:
		pubdict_by_year[year].sort(key=lambda x: (x.uid[0], -int(x.uid[1:])))
	
	# Get a reverse-sorted year list
	year_list = list(pubdict_by_year.keys())
	year_list.sort(reverse=True)
	
	return pubdict_by_year, year_list


# For admin page
def build_profile_dict_by_degree(prf_items):
	prfdict_by_degree = defaultdict(list)

	# Append to corresponding degree list in dict
	for prf in prf_items:
		prfdict_by_degree[prf.degree].append(prf)
	
	# Sort each degree list by alphabetical order of name
	for degree in prfdict_by_degree:
		prfdict_by_degree[degree].sort(key=lambda x: x.name)
	
	# Get a reverse-sorted degree list: Staff, Professor, PostDoc, PhD, MS, Alumni
	degree_list = list(prfdict_by_degree.keys())
	degree_list.sort(reverse=True)

	return prfdict_by_degree, degree_list


# For main page
def build_profile_dict(prf_items):
	prfdict_by_entry_semester = defaultdict(list)
	
	# Append to corresponding entry semester list in dict
	for prf in prf_items:
		prfdict_by_entry_semester[prf.semester_of_entry].append(prf)

	# Sort each entry semester list by alphabetical order of name
	for sem in prfdict_by_entry_semester:
		prfdict_by_entry_semester[sem].sort(key=lambda x: x.name)

	# Get a sorted entry semester list : 오래 있었던 사람일수록 제일 먼저 나옴.
	semester_list = list(prfdict_by_entry_semester.keys())
	semester_list.sort()

	return prfdict_by_entry_semester, semester_list


def semester_to_view(sem):
	# (2022-1 => August 2022, 2022-2 => February 2023)
	year, semester = sem.split("-")
	if semester == "1":
		month = "August"
	elif semester == "2":
		month = "February"
		year = str(int(year) + 1)
	return month + " " + year


def alumni_destination(prf):
	"""Destination text = everything after the first comma of the note field."""
	note = prf.note or ""
	return note.split(",", 1)[1].strip() if "," in note else ""


def classify_alumni_destination(dest):
	"""Bucket an alumnus's destination into professor / academia / industry / unknown."""
	d = (dest or "").lower()
	if not d:
		return "unknown"
	if "professor" in d or "faculty" in d:
		return "professor"
	# Corporate research labs (e.g. "Samsung Advanced Institute of Technology") are industry
	# even though they contain academic-sounding words, so check company markers first.
	if any(k in d for k in ["samsung", "electronics", " corp", "corp.", "inc.", "inc ",
							 " ltd", "telecom", "webtoon"]):
		return "industry"
	academia_kw = ["university", "univ.", "institute of technology", "postdoc",
				   "post-doc", "kaist", "polytechnic", "college", "research fellow", "ph.d"]
	if any(k in d for k in academia_kw) or re.search(r"\b(mit|cmu|eth|kth|epfl)\b", d):
		return "academia"
	return "industry"


def build_alumni_stats(prf_items):
	"""Network summary: totals of alumni in academia (incl. professors) vs industry."""
	total = professors = academia = industry = 0
	for p in prf_items:
		if not p.semester_of_graduation:
			continue
		total += 1
		cat = classify_alumni_destination(alumni_destination(p))
		if cat == "industry":
			industry += 1
		else:
			# professor, university/postdoc, or a graduate continuing in research
			# (no company listed) all count as academia; professors are a subset.
			academia += 1
			if cat == "professor":
				professors += 1
	return {"total": total, "professors": professors,
			"academia": academia, "industry": industry}


def build_alumni_dict(prf_items):
	# Alumni are split into degree sections (Ph.D., M.S.), each sorted by
	# graduation semester (newest first). The graduated degree is the first
	# comma-token of the note field (e.g. "PhD, Naver Corp." => "PhD").
	groups = defaultdict(list)

	for prf in prf_items:
		if not prf.semester_of_graduation:
			continue
		degree = prf.note.split(",")[0].strip() or "Others"
		groups[degree].append(prf)

	# Within a section: newest graduation first, then name (stable sort).
	for degree in groups:
		groups[degree].sort(key=lambda x: x.name)
		groups[degree].sort(key=lambda x: x.semester_of_graduation, reverse=True)

	# Section order: Ph.D. first, then M.S., then Post-Docs, then any leftover degrees.
	label = {"PhD": "Ph.D.", "MS": "M.S.", "PostDoc": "Post-Docs"}
	order = ["PhD", "MS", "PostDoc"]
	section_keys = [d for d in order if d in groups] + \
				   [d for d in groups if d not in order]

	# Each section: (display label, degree token, [(profile, grad_view), ...])
	sections = []
	for degree in section_keys:
		people = [(p, semester_to_view(p.semester_of_graduation)) for p in groups[degree]]
		sections.append((label.get(degree, degree), degree, people))

	return sections

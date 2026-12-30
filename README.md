# DAVIAN Lab 홈페이지

`davian.kaist.ac.kr`의 정적 버전입니다. `data/`의 YAML 파일을 고쳐 `main`에 올리면 GitHub Actions가 HTML을 만들어 GitHub Pages에 배포합니다. 서버와 DB, 관리자 페이지는 없습니다.

## 내용 수정하기

| 바꿀 내용 | 파일 | 이미지 폴더 |
|---|---|---|
| 멤버 | `data/people.yaml` | `static/image_db/profiles/` |
| 논문 | `data/publications.yaml` | `static/image_db/publications/` |
| 뉴스 | `data/news.yaml` | `static/image_db/articles/` |
| 갤러리 | `data/gallery.yaml` | `static/image_db/gallery/` |

새 항목은 파일 맨 위에 추가합니다. `id`는 쓰지 않아도 됩니다. 기존 항목의 `id`는 바꾸지 마세요.

**멤버**

```yaml
- name: Gildong Hong
  degree: MS                  # Professor, PostDoc, PhD, MS, Staff, Alumni
  semester_of_entry: 2026-2
  interests: Computer Vision, NLP
  email: gildong@kaist.ac.kr
  personal_url: https://example.com
  image: gildong_hong.jpg     # 3:4 비율, 600x800 권장
```

졸업하면 `degree`를 `Alumni`로 바꾸고 `semester_of_graduation: 2026-1`과 `note: PhD, 현재 소속`을 넣습니다. `note`의 첫 단어(PhD, MS, PostDoc)로 졸업생 구역이 정해집니다.

**논문**

```yaml
- uid: C217                   # 학회 C, 저널 J. 가장 큰 번호 + 1
  title: Paper Title
  url: https://...            # PDF 링크, 없으면 생략
  authors: Gildong Hong,* Jane Doe,* and Jaegul Choo
  venue: EACL                 # 저널은 생략하고 details에 저널 이름
  venue_fullname: Conference of the European Chapter of the Association for Computational Linguistics
  details: Findings of EACL
  year: 2027
  acceptance_rate: 24.6
  arxiv_url: https://arxiv.org/abs/...
  research_theme: Large Language Models & NLP   # 여러 개는 ;로 구분
```

이 저장소에는 홈페이지에 공개되는 정보만 올립니다. 개인 전화번호는 넣지 마세요.

## 내 컴퓨터에서 확인하기

```bash
pip install -r requirements.txt
python build.py --relative
```

`_site/index.html`을 브라우저로 열면 됩니다. 필수 항목이 빠졌거나 이미지 파일이 없으면 빌드가 멈추고 어느 항목인지 알려줍니다. PR에서도 같은 검사를 합니다.

## 구조

- `build.py`: `data/`와 `templates/`로 `_site/`를 만듭니다.
- `site_utils.py`: 연구 주제, 학회 분류, 통계 계산. 새 학회의 색 분류는 `VENUE_CATEGORY`에 추가합니다.
- `templates/`: 페이지 디자인
- `static/`: 이미지, CSS, JS

## 배포 설정 (처음 한 번)

1. Settings > Pages에서 Source를 **GitHub Actions**로 바꿉니다. 비공개 저장소는 유료 요금제에서만 가능합니다.
2. Actions에서 `Build and deploy site`를 실행하고 `davian-lab.github.io/davian-web-v2`에서 확인합니다.
3. Settings > Pages의 Custom domain에 `davian.kaist.ac.kr`을 넣습니다.
4. KAIST ICT에서 `davian.kaist.ac.kr`의 Target을 CNAME `davian-lab.github.io`로 변경 신청합니다.
5. 연결되면 `Build and deploy site`를 다시 실행하고 Enforce HTTPS를 켭니다.

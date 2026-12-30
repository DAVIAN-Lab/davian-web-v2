$(function () {
	var $video_a = $(".main_visual .main_slider #videobcg");
	var $main_visual = $(".main_visual .main_slider");
	var $visualList = $(".main_visual .main_slider .slide_box > div");
	var $visual_length = $visualList.length;
	var _visualNum = 0;
	var _visualIn = 0;
	var setT = 0;

	function autoVisual() {
		_visualIn = setInterval(function () {
			if (_visualNum > $visual_length - 2) {
				_visualNum = 0;
			} else {
				_visualNum++;
			}
			fadeEvent(_visualNum)
		}, 7000)
	}
	autoVisual()

	function fadeEvent(targets) {
		$visualList.removeClass("on");
		$main_visual.eq(targets).addClass("on");
		$visualList.eq(targets).addClass("on");

		// target idx 가 1일 때 영상이 나옴. 그 때 타임 리셋시키고 재생.
		if (targets === 1) {
			$video_a.get(0).currentTime = 0;
			$video_a.get(0).play();
		}
		// setTimeout(function(){
		// 	$video_a.get(0).load();
		// 	$video_a.get(0).play();
		// },500);

		$(".thum li").removeClass("on").eq(targets).addClass("on");
	}
	$visualList.each(function (i) {
		$(".thum").append("<li></li>")
		setTimeout(function () {
			$(".thum li").eq(0).addClass("on")
		}, 100);
	})
	$(".thum").append("<li class='last'></li>")

	$(".thum li.last").click(function () {
		clearInterval(_visualIn);
		clearTimeout(setT);
		if (!$(this).hasClass("play")) {
			$(this).addClass("play");
		} else {
			$(this).removeClass("play");
			autoVisual()
		}
		bool = false;
	})

	$(".thum li").click(function () {
		var idx = $(this).index();
		if ($visual_length > idx) {
			$(".thum li").removeClass("on").eq(idx).addClass("on");
			clearInterval(_visualIn);
			clearTimeout(setT)
			fadeEvent(idx);
			setT = setTimeout(function () {
				autoVisual()
			}, 3000)
			_visualNum = idx;
		}
	})

	$(".main_visual button").click(function () {
		clearInterval(_visualIn);
		if ($(this).hasClass("slick-prev")) {
			(_visualNum < 1) ? _visualNum = $visual_length - 1 : _visualNum--;
		} else {
			(_visualNum > $visual_length - 2) ? _visualNum = 0 : _visualNum++;
		}
		fadeEvent(_visualNum);
		autoVisual();
	})
	$(".main_visual .main_slider .slide_box > div").eq(0).addClass("on");

	$("body").mousemove(function (e) { //마우스 움직일때마다
		var x = e.pageX; //넓이값 변수 마우스움직일때마다 x값 계산
		var y = e.pageY; //높이값 변수 마우스움직일때마다 y값 계산
		setTimeout(function () { $("#cursor_e").css({ 'top': y, 'left': x }); }, 150);
	});

	$('#main .con03 ul li').hover(function () {
		$('#cursor_e').addClass("on");
	}, function () {
		$('#cursor_e').removeClass("on");
	});

	$(window).scroll(function () {
		var scroll = $(this).scrollTop(),
			$item1 = $('.con01 .bg_wrap .cir01'),
			$item2 = $('.con01 .bg_02 .cir01'),
			$item3 = $('.con01 .bg_02 .cir02'),
			$item4 = $('.con01 .bg_02 .cir03'),
			$item5 = $('.con01 .bg_02 .cir04'),
			$item6 = $('.con01 .bg_02 .cir05'),
			$item7 = $('.con02 .c_t .inner .cir01'),
			$item8 = $('.con02 .c_b .bg_03 .cir01'),
			$item9 = $('.con02 .c_b .bg_03 .cir02'),
			$item10 = $('.con02 .c_b .bg_03 .cir03');
		// $pro_bg = $('#pro_bg'),
		// $white_bg = $('#white_bg');

		$item1.css({
			'transform': 'translate3d(' + 0 + 'px, ' + scroll * 0.08 + 'px, ' + 0 + 'px )'
		});
		$item2.css({
			'transform': 'translate3d(' + 0 + 'px, ' + scroll * 0.02 + 'px, ' + 0 + 'px )'
		});
		$item3.css({
			'transform': 'translate3d(' + 0 + 'px, ' + scroll * -0.06 + 'px, ' + 0 + 'px )'
		});
		$item4.css({
			'transform': 'translate3d(' + 0 + 'px, ' + scroll * -0.02 + 'px, ' + 0 + 'px )'
		});
		$item5.css({
			'transform': 'translate3d(' + 0 + 'px, ' + scroll * 0.04 + 'px, ' + 0 + 'px )'
		});
		$item6.css({
			'transform': 'translate3d(' + 0 + 'px, ' + scroll * -0.06 + 'px, ' + 0 + 'px )'
		});
		$item7.css({
			'transform': 'translate3d(' + 0 + 'px, ' + scroll * -0.08 + 'px, ' + 0 + 'px )'
		});
		$item8.css({
			'transform': 'translate3d(' + 0 + 'px, ' + scroll * 0.02 + 'px, ' + 0 + 'px )'
		});
		$item9.css({
			'transform': 'translate3d(' + 0 + 'px, ' + scroll * 0.01 + 'px, ' + 0 + 'px )'
		});
		$item10.css({
			'transform': 'translate3d(' + 0 + 'px, ' + scroll * -0.01 + 'px, ' + 0 + 'px )'
		});
		//
		// $pro_bg.css({
		//   'transform': 'translate3d(' + 0 + 'px, ' + -scroll * 0.08 + 'px, ' + 0 + 'px )'
		// });
	});
});

(function ($) {
	var pathes2 = $('svg').find('.st');
	pathes2.each(function (i, path) {
		var total_length = path.getTotalLength(); // 1번 부분

		path.style.strokeDasharray = total_length + " " + total_length; // 2번 부분
		path.style.strokeDashoffset = total_length; // 3번 부분
		// 4번 부분
	});
})(jQuery);

$(function () {
	$(window).scroll(function () {
		var top = $(window).scrollTop();
		var con0 = $('.con01').offset();
		if (top > con0.top) {
			$('#header').addClass('act');
		} else if (top > con0.top - 400) {
			$('.con01').addClass('on');
		} else {
			$('#header').removeClass('act');
		}
		var con1 = $('.con02').offset();
		if (top > con1.top - 400) {
			$('.con02').addClass('on');
		}
		var con2 = $('.con02 .c_b').offset();
		if (top > con2.top - 400) {
			$('.con02 .c_b').addClass('on');
		}
		var con3 = $('.con03').offset();
		if (top > con3.top - 400) {
			$('.con03').addClass('on');
			$('.con03 ul').addClass('on');
			// 아이콘 1
			setTimeout(function () {
				$('.icon01 .st1').animate({
					"strokeDashoffset": 0
				}, 2000);
			}, 100);
			setTimeout(function () {
				$('.icon01 .st2').animate({
					"strokeDashoffset": 0
				}, 2000);
			}, 100);
			setTimeout(function () {
				$('.icon01 .st3').animate({
					"strokeDashoffset": 0
				}, 2000);
			}, 300);
			setTimeout(function () {
				$('.icon01 .st4').animate({
					"strokeDashoffset": 0
				}, 2000);
			}, 400);
			setTimeout(function () {
				$('.icon01 .st5').animate({
					"strokeDashoffset": 0
				}, 2000);
			}, 500);
			setTimeout(function () {
				$('.icon01 .st').animate({
					"strokeDashoffset": 0
				}, 2000);
			}, 900);

			// 아이콘2
			setTimeout(function () {
				$('.icon02 .st0').animate({
					"strokeDashoffset": 0
				}, 3000);
			}, 100);
			setTimeout(function () {
				$('.icon02 .st1').animate({
					"strokeDashoffset": 0
				}, 3000);
			}, 100);
			setTimeout(function () {
				$('.icon02 .st2').animate({
					"strokeDashoffset": 0
				}, 1500);
			}, 300);
			setTimeout(function () {
				$('.icon02 .st3').animate({
					"strokeDashoffset": 0
				}, 3000);
			}, 400);
			setTimeout(function () {
				$('.icon02 .st4').animate({
					"strokeDashoffset": 0
				}, 2000);
			}, 500);
			setTimeout(function () {
				$('.icon02 .st5').animate({
					"strokeDashoffset": 0
				}, 2000);
			}, 600);
			setTimeout(function () {
				$('.icon02 .st6').animate({
					"strokeDashoffset": 0
				}, 2000);
			}, 700);
			setTimeout(function () {
				$('.icon02 .st7').animate({
					"strokeDashoffset": 0
				}, 2000);
			}, 800);

			// 아이콘3
			setTimeout(function () {
				$('.icon03 .st0').animate({
					"strokeDashoffset": 0
				}, 3000);
			}, 100);
			setTimeout(function () {
				$('.icon03 .st1').animate({
					"strokeDashoffset": 0
				}, 3000);
			}, 100);
			setTimeout(function () {
				$('.icon03 .st2').animate({
					"strokeDashoffset": 0
				}, 3000);
			}, 300);
			setTimeout(function () {
				$('.icon03 .st3').animate({
					"strokeDashoffset": 0
				}, 3000);
			}, 400);
			setTimeout(function () {
				$('.icon03 .st4').animate({
					"strokeDashoffset": 0
				}, 2000);
			}, 500);

			// 아이콘4
			setTimeout(function () {
				$('.icon04 .st0').animate({
					"strokeDashoffset": 0
				}, 3000);
			}, 100);
			setTimeout(function () {
				$('.icon04 .st1').animate({
					"strokeDashoffset": 0
				}, 3000);
			}, 100);
			setTimeout(function () {
				$('.icon04 .st2').animate({
					"strokeDashoffset": 0
				}, 3000);
			}, 300);
			setTimeout(function () {
				$('.icon04 .st3').animate({
					"strokeDashoffset": 0
				}, 3000);
			}, 400);
			setTimeout(function () {
				$('.icon04 .st4').animate({
					"strokeDashoffset": 0
				}, 1500);
			}, 1000);

			// 아이콘5
			setTimeout(function () {
				$('.icon05 .st0').animate({
					"strokeDashoffset": 0
				}, 2000);
			}, 100);
			setTimeout(function () {
				$('.icon05 .st1').animate({
					"strokeDashoffset": 0
				}, 2000);
			}, 1200);
			setTimeout(function () {
				$('.icon05 .st2').animate({
					"strokeDashoffset": 0
				}, 2000);
			}, 1200);
			setTimeout(function () {
				$('.icon05 .st3').animate({
					"strokeDashoffset": 0
				}, 2000);
			}, 1400);

			// 아이콘6
			setTimeout(function () {
				$('.icon06 .st0').animate({
					"strokeDashoffset": 0
				}, 2000);
			}, 100);
			setTimeout(function () {
				$('.icon06 .st1').animate({
					"strokeDashoffset": 0
				}, 2000);
			}, 300);
			setTimeout(function () {
				$('.icon06 .st2').animate({
					"strokeDashoffset": 0
				}, 2000);
			}, 500);
			setTimeout(function () {
				$('.icon06 .st3').animate({
					"strokeDashoffset": 0
				}, 2000);
			}, 700);
			setTimeout(function () {
				$('.icon06 .st4').animate({
					"strokeDashoffset": 0
				}, 2000);
			}, 900);
			setTimeout(function () {
				$('.icon06 .st5').animate({
					"strokeDashoffset": 0
				}, 2000);
			}, 1100);
			setTimeout(function () {
				$('.icon06 .st6').animate({
					"strokeDashoffset": 0
				}, 2000);
			}, 1300);
			setTimeout(function () {
				$('.icon06 .st7').animate({
					"strokeDashoffset": 0
				}, 2000);
			}, 1300);
			setTimeout(function () {
				$('.icon06 .st8').animate({
					"strokeDashoffset": 0
				}, 2000);
			}, 1300);
		}
	});
})

$(document).ready(function () {
	$(".m_menu").click(function () {
		$(".all_menu").addClass('on');
	});

	$(".all_menu .close_b").click(function () {
		$(".all_menu").removeClass('on');
	});
});

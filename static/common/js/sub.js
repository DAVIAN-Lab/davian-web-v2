$(document).ready(function () {
    setTimeout(function () {
        $('#sub .bg_wrap').addClass('on');
    }, 100);
});

$(function () {
    $(window).scroll(function () {
        var top = $(window).scrollTop();
        $item1 = $('.bg_wrap .bg01');
        $item2 = $('.bg_wrap .bg02');
        $item3 = $('.bg_wrap .bg03');
        $item4 = $('.bg_wrap .bg04');
        $item5 = $('.bg_wrap .bg05');
        $item6 = $('.bg_wrap .bg06');
        $item7 = $('.bg_wrap .bg07');

        $item1.css({
            'transform': 'translate3d(' + 0 + 'px, ' + top * 0.08 + 'px, ' + 0 + 'px )'
        });
        $item2.css({
            'transform': 'translate3d(' + 0 + 'px, ' + top * 0.02 + 'px, ' + 0 + 'px )'
        });
        $item3.css({
            'transform': 'translate3d(' + 0 + 'px, ' + top * -0.06 + 'px, ' + 0 + 'px )'
        });
        $item4.css({
            'transform': 'translate3d(' + 0 + 'px, ' + top * -0.02 + 'px, ' + 0 + 'px )'
        });
        $item5.css({
            'transform': 'translate3d(' + 0 + 'px, ' + top * 0.04 + 'px, ' + 0 + 'px )'
        });
        $item6.css({
            'transform': 'translate3d(' + 0 + 'px, ' + top * -0.06 + 'px, ' + 0 + 'px )'
        });
        $item7.css({
            'transform': 'translate3d(' + 0 + 'px, ' + top * -0.06 + 'px, ' + 0 + 'px )'
        });

        var con0 = $('.con0').offset();
        if (top > con0.top) {
            $('#header').addClass('act');
        } else if (top > con0.top - 200) {
            // $('.con01').addClass('on');
        } else {
            $('#header').removeClass('act');
        }
    });
})

$(function () {
    // 아이콘1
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

$(document).ready(function () {
    $(".m_menu").click(function () {
        $(".all_menu").addClass('on');
    });
    $(".all_menu .close_b").click(function () {
        $(".all_menu").removeClass('on');
    });
});
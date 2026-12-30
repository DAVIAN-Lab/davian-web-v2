$(function () {
    $('#sub.people .tab_box ul li').eq(0).click(function () {
        $('#sub.people .tab_box ul li').removeClass('on');
        $(this).addClass('on');
        $('html, body').animate({
            scrollTop: $('#postdoc').offset().top - 160
        }, 500);
    });

    $('#sub.people .tab_box ul li').eq(1).click(function () {
        $('#sub.people .tab_box ul li').removeClass('on');
        $(this).addClass('on');
        $('html, body').animate({
            scrollTop: $('#phd').offset().top - 160
        }, 500);
    });

    $('#sub.people .tab_box ul li').eq(2).click(function () {
        $('#sub.people .tab_box ul li').removeClass('on');
        $(this).addClass('on');
        $('html, body').animate({
            scrollTop: $('#ms').offset().top - 160
        }, 500);
    });

    $('#sub.people .tab_box ul li').eq(3).click(function () {
        $('#sub.people .tab_box ul li').removeClass('on');
        $(this).addClass('on');
        $('html, body').animate({
            scrollTop: $('#staff').offset().top - 160
        }, 500);
    });

    $('#sub.people .tab_box ul li').eq(4).click(function () {
        $('#sub.people .tab_box ul li').removeClass('on');
        $(this).addClass('on');
        $('html, body').animate({
            scrollTop: $('#alumni').offset().top - 160
        }, 500);
    });

    var tab1 = $('.list_wrap').offset();
    if (top > tab1.top - 100) {
        $('.tab_box').addClass('act');
    } else {
        $('.tab_box').removeClass('act');
    }

    var asd = $('.list_wrap #postdoc').offset();
    if (top > asd.top - 500) {
        $('#sub.people .tab_box ul li').removeClass('on');
        $('#sub.people .tab_box ul li').eq(0).addClass('on');
    }

    var asd2 = $('.list_wrap #phd').offset();
    if (top > asd2.top - 500) {
        $('#sub.people .tab_box ul li').removeClass('on');
        $('#sub.people .tab_box ul li').eq(1).addClass('on');
    }

    var asd3 = $('.list_wrap #ms').offset();
    if (top > asd3.top - 500) {
        $('#sub.people .tab_box ul li').removeClass('on');
        $('#sub.people .tab_box ul li').eq(2).addClass('on');
    }

    var asd4 = $('.list_wrap #staff').offset();
    if (top > asd4.top - 500) {
        $('#sub.people .tab_box ul li').removeClass('on');
        $('#sub.people .tab_box ul li').eq(3).addClass('on');
    }

    var asd5 = $('.list_wrap #alumni').offset();
    if (top > asd5.top - 500) {
        $('#sub.people .tab_box ul li').removeClass('on');
        $('#sub.people .tab_box ul li').eq(4).addClass('on');
    }
});
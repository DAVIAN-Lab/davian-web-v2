var imageIndex = 1;
var collageModal = document.getElementById("collage_modal_i");

// When the user clicks anywhere outside of the modal, close it
window.addEventListener("click", function (event) {
    if (event.target === collageModal)
        collageModal.style.display = "none";
});

function currentImage(idx) {
    const mediaQuery = window.matchMedia('(min-width: 801px)');
    if (mediaQuery.matches) showImages(imageIndex = idx);
}

function showImages(idx) {
    var idx;
    var images = document.getElementsByClassName("collage_images");
    console.log(images[idx]);
    if (idx > images.length) { imageIndex = 1 }
    if (idx < 1) { slideIndex = images.length }
    for (i = 0; i < images.length; i++) {
        images[i].style.display = "none";
    }
    images[imageIndex].style.display = "block";
    collageModal.style.display = "block";
}

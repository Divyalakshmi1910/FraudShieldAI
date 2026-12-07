const exploreButton = document.getElementById("exploreButton");
exploreButton.addEventListener("click", function () {

    document.getElementById("features").scrollIntoView({
        behavior: "smooth"
    });

});
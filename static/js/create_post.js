document.addEventListener("DOMContentLoaded", function () {
  const imageInput = document.getElementById("image");
  const previewImage = document.getElementById("preview-image");

  imageInput.addEventListener("change", function () {
    const file = this.files[0];

    if (!file) {
      previewImage.src = "/static/images/no_image.png";
      return;
    }

    const reader = new FileReader();

    reader.onload = function (event) {
      previewImage.src = event.target.result;
    };

    reader.readAsDataURL(file);
  });
});

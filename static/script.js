const imageInput = document.getElementById("image-input");
const previewImage = document.getElementById("preview-image");
const previewText = document.getElementById("preview-text");
const extractBtn = document.getElementById("extract-btn");
const outputText = document.getElementById("output-text");
const errorBox = document.getElementById("error");

imageInput.addEventListener("change", function () {
    const file = imageInput.files[0];

    if (file) {
        const reader = new FileReader();

        reader.onload = function (event) {
            previewImage.src = event.target.result;
            previewImage.style.display = "block";
            previewText.style.display = "none";
        };

        reader.readAsDataURL(file);
    }
});

extractBtn.addEventListener("click", function () {
    const file = imageInput.files[0];

    if (!file) {
        errorBox.innerText = "Please upload an image first.";
        return;
    }

    errorBox.innerText = "";
    outputText.value = "Processing image... Please wait.";

    const formData = new FormData();
    formData.append("image", file);

    fetch("/extract", {
        method: "POST",
        body: formData
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            outputText.value = data.text;
        } else {
            outputText.value = "";
            errorBox.innerText = data.message;
        }
    })
    .catch(() => {
        outputText.value = "";
        errorBox.innerText = "Server error. Please try again.";
    });
});

document.getElementById("copy-btn").addEventListener("click", function () {
    outputText.select();
    document.execCommand("copy");
    alert("Text copied successfully!");
});

document.getElementById("download-btn").addEventListener("click", function () {
    const text = outputText.value;

    if (text.trim() === "") {
        alert("No text available to download.");
        return;
    }

    const blob = new Blob([text], { type: "text/plain" });
    const link = document.createElement("a");

    link.href = URL.createObjectURL(blob);
    link.download = "extracted_text.txt";
    link.click();
});

document.getElementById("theme-toggle").addEventListener("click", function () {
    document.body.classList.toggle("dark");

    if (document.body.classList.contains("dark")) {
        this.innerText = "☀️ Light Mode";
    } else {
        this.innerText = "🌙 Dark Mode";
    }
});
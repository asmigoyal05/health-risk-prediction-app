// ================= FORM + JSON =================
const form = document.getElementById("healthForm");

if (form) {
    form.addEventListener("submit", function (e) {
        e.preventDefault(); // stop normal form submit

        const data = {
            age: form.age.value,
            gender: form.gender.value,
            bp: form.bp.value,
            sugar: form.sugar.value,
            bmi: form.bmi.value,
            heart_rate: form.heart_rate.value,
            smoking: form.smoking.value,
            activity: form.activity.value,
            family_history: form.family_history.value
        };

        showLoader();

        fetch("/predict", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(data)
        })
        .then(response => response.text())
        .then(html => {
            document.body.innerHTML = html;
        })
        .catch(error => {
            alert("Something went wrong!");
            console.error(error);
        });
    });
}

// ================= LOADER =================
function showLoader() {
    const loader = document.createElement("div");
    loader.className = "loader";
    loader.innerText = "Analyzing health data...";
    document.body.appendChild(loader);
}
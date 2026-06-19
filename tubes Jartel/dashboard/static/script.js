async function openRR() {

    document.getElementById("rr-result").textContent =
    "Menjalankan 9 request...";

    let output = "";

    for(let i=1;i<=9;i++){

        const response =
        await fetch("http://localhost:8081/api");
    }

    document.getElementById("rr-result").textContent =
    output;

    setTimeout(() => {
        window.open("http://localhost:8081","_blank");
    },500);
}

async function openLC() {

    document.getElementById("lc-result").textContent =
    "Menjalankan 9 request...";

    let output = "";

    for(let i=1;i<=9;i++){

        const response =
        await fetch("http://localhost:8082/api");
    }

    document.getElementById("lc-result").textContent =
    output;

    setTimeout(() => {
        window.open("http://localhost:8082","_blank");
    },500);
}

async function startWeb(name) {

    try {

        const response =
        await fetch(`http://localhost:9000/start/${name}`);

        const data =
        await response.json();

        const status =
        document.getElementById(`status-${name}`);

        status.innerHTML =
        "● ONLINE";

        status.className =
        "online";

    } catch(error) {

        alert("Gagal start " + name);
    }
}

async function stopWeb(name) {

    try {

        const response =
        await fetch(`http://localhost:9000/stop/${name}`);

        const data =
        await response.json();

        const status =
        document.getElementById(`status-${name}`);

        status.innerHTML =
        "● OFFLINE";

        status.className =
        "offline";

    } catch(error) {

        alert("Gagal stop " + name);
    }
}
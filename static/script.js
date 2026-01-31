function submitGuess() {
    const guess = document.getElementById("guess").value;

    fetch("/guess", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ guess: guess })
    })
    .then(res => res.json())
    .then(data => {
        document.getElementById("result").innerHTML = data.result;
        if (data.gameOver) {
            document.querySelector("button").disabled = true;
        }
    });
}

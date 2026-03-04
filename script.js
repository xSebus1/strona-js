const oblicz_btn = document.querySelector("#baton") // Przycisk "Oblicz"

oblicz_btn.addEventListener("click", (e) => {
    e.preventDefault()

    document.querySelector("#dokad").value
    const liczba_doroslych = document.querySelector("#dorosli").value
    const liczba_dzieci = document.querySelector("#dzieci").value

    const termin = document.querySelector("#terminek").value
    const ulga = document.querySelector("input[name='ulga']:checked").value

    const koszta_wycieczki = document.querySelector('#koszta')
    const dzien_wyieczki = document.querySelector("#dzien")

    dzien_wyieczki.textContent = termin

    koszta_wycieczki.textContent = 10000 * (ulga * 0.1) + "zł"
})

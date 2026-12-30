const inp_add = document.getElementById("add-input")
const add_btn = document.getElementById("add-btn")
const board = document.getElementById("board")

async function load_data() {
    const res = await fetch(`http://127.0.0.1:8000/postits`)
    const notes = await res.json()
    board.innerHTML = ""
    notes.forEach((note, idx) => {
        const card = document.createElement("div")
        card.className = "note-card"
        card.textContent = note.text

        const del_btn = document.createElement("button")
        del_btn.className = "delete-btn"
        del_btn.textContent = "Delete your note"

        board.appendChild(card)
        card.appendChild(del_btn)

        del_btn.addEventListener("click", async() => {
        const res = await fetch(`http://127.0.0.1:8000/postits?index=${encodeURIComponent(idx)}`, {
            method: "DELETE"
        })
         load_data()
        })
    })
}

add_btn.addEventListener("click", async() => {
    const text = inp_add.value
    const res = await fetch(`http://127.0.0.1:8000/postits?text=${encodeURIComponent(text)}`, {
        method: "POST"
    })
    inp_add.value = ""
    load_data()
})

load_data()
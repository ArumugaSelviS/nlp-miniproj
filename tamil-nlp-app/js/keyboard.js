const layouts = {
    uyir: [
        ["அ","ஆ","இ","ஈ","உ","ஊ","எ","ஏ","ஐ","ஒ","ஓ","ஔ"]
    ],

    mei: [
        ["க","ங","ச","ஞ","ட","ண","த","ந","ப","ம","ய","ர"],
        ["ல","வ","ழ","ள","ற","ன"]
    ],

    // IMPORTANT: vowel signs (not full letters)
    uyirmei: [
        ["ா","ி","ீ","ு","ூ","ெ","ே","ை","ொ","ோ","ௌ","்"]
    ],

    engal: [
        ["௦","௧","௨","௩","௪","௫","௬","௭","௮","௯"]
    ]
};

let current = "uyir";

function renderKeyboard() {
    const keyboard = document.getElementById("keyboard");
    keyboard.innerHTML = "";

    layouts[current].forEach(row => {
        let rowDiv = document.createElement("div");
        rowDiv.className = "key-row";

        row.forEach(key => {
            let btn = document.createElement("button");
            btn.className = "key";
            btn.innerText = key;
            btn.addEventListener("click", () => insert(key));
            rowDiv.appendChild(btn);
        });

        keyboard.appendChild(rowDiv);
    });

    // bottom row
    let bottomRow = document.createElement("div");
    bottomRow.className = "bottom-row";
    
    let backspaceBtn = document.createElement("button");
    backspaceBtn.className = "key action";
    backspaceBtn.innerText = "⌫ நீக்கு";
    backspaceBtn.addEventListener("click", backspace);
    bottomRow.appendChild(backspaceBtn);
    
    let spaceBtn = document.createElement("button");
    spaceBtn.className = "space-bar";
    spaceBtn.innerText = "இடைவெளி";
    spaceBtn.addEventListener("click", () => insert(" "));
    bottomRow.appendChild(spaceBtn);
    
    let enterBtn = document.createElement("button");
    enterBtn.className = "key action";
    enterBtn.innerText = "↵ Enter";
    enterBtn.addEventListener("click", () => insert("\n"));
    bottomRow.appendChild(enterBtn);
    
    keyboard.appendChild(bottomRow);
}

// tab switching
document.querySelectorAll(".k-tab").forEach((tab, i) => {
    tab.addEventListener("click", () => {
        document.querySelectorAll(".k-tab").forEach(t => t.classList.remove("active"));
        tab.classList.add("active");

        if (i === 0) current = "uyir";
        if (i === 1) current = "mei";
        if (i === 2) current = "uyirmei";
        if (i === 3) current = "engal";

        renderKeyboard();
    });
});
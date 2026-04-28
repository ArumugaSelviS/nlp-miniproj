// Tamil vowel signs (Uyirmei markers)
const vowelSigns = ["ா","ி","ீ","ு","ூ","ெ","ே","ை","ொ","ோ","ௌ"];

// Mei letters
const meiLetters = [
    "க","ங","ச","ஞ","ட","ண","த","ந","ப","ம",
    "ய","ர","ல","வ","ழ","ள","ற","ன"
];

// Pulli (virama)
const pulli = "்";

function insert(letter) {
    let textarea = document.getElementById("textInput");
    let text = textarea.value;
    let lastChar = text.slice(-1);

    // CASE 1: Mei + vowel sign → combine
    if (vowelSigns.includes(letter) && meiLetters.includes(lastChar)) {
        textarea.value = text.slice(0, -1) + lastChar + letter;
    }

    // CASE 2: Mei + pulli (்)
    else if (letter === pulli && meiLetters.includes(lastChar)) {
        textarea.value += letter;
    }

    // CASE 3: Default
    else {
        textarea.value += letter;
    }

    updateStats();
}

// Backspace
function backspace() {
    let textarea = document.getElementById("textInput");
    textarea.value = textarea.value.slice(0, -1);
    updateStats();
}

// Clear (optional)
function clearText() {
    document.getElementById("textInput").value = "";
    updateStats();
}

// Stats
function updateStats() {
    let text = document.getElementById("textInput").value;
    let chars = text.length;
    let words = text.trim().split(/\s+/).filter(Boolean).length;

    document.getElementById("stats").innerText =
        `${chars} எழுத்துக்கள் • ${words} சொற்கள்`;
}

// Grammar checking function - calls backend API
async function checkGrammar() {
    let text = document.getElementById("textInput").value;

    if (!text) {
        alert("உரை உள்ளிடவும்");
        return;
    }

    const outputText = document.getElementById("outputText");
    outputText.innerText = "⏳ சரிபார்க்கப்படுகிறது...";

    try {
        const response = await fetch('http://localhost:5000/api/check-grammar', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ text: text })
        });

        const data = await response.json();

        if (data.status === 'success') {
            outputText.innerHTML = `<div class="success-message">✅ ${data.message}</div>`;
        } else if (data.status === 'error') {
            outputText.innerHTML = `
                <div class="error-message">
                    <p><strong>⚠️ பிழை கண்டறியப்பட்டது:</strong></p>
                    <p><strong>அசல்:</strong> ${data.original}</p>
                    <p><strong>பரிந்துரை:</strong> ${data.suggestion}</p>
                    <p><strong>காரணம்:</strong> ${data.reason}</p>
                </div>
            `;
        } else {
            outputText.innerText = `❌ பிழை: ${data.error || 'அறியப்படாத பிழை'}`;
        }
    } catch (error) {
        outputText.innerHTML = `
            <div class="error-message">
                <p>❌ சேவையுடன் இணைக்க முடியவில்லை</p>
                <p>தயவு செய்து பின்வருவதை உறுதி செய்யவும்:</p>
                <ol>
                    <li>Flask சேவை இயங்குகிறது (http://localhost:5000)</li>
                    <li>Stanza தமிழ் மாதிரி பதிவிறக்கப்பட்டுள்ளது</li>
                </ol>
                <p style="font-size: 12px; color: #666;">பிழை: ${error.message}</p>
            </div>
        `;
        console.error('Grammar check error:', error);
    }
}

async function summarizeText() {
    let text = document.getElementById("textInput").value;

    if (!text) {
        alert("உரை உள்ளிடவும்");
        return;
    }

    const outputText = document.getElementById("outputText");
    const summaryStats = document.getElementById("summaryStats");
    
    if (outputText) outputText.innerHTML = "⏳ சுருக்கம் செயல்பட்டு வருகிறது...";
    if (summaryStats) summaryStats.style.display = "none";

    const compressionSlider = document.getElementById("compressionSlider");
    const compressionRatio = compressionSlider ? (parseFloat(compressionSlider.value) / 100) : 0.4;

    try {
        const response = await fetch('http://localhost:5000/api/summarize', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ 
                text: text,
                compression_ratio: compressionRatio
            })
        });

        const data = await response.json();

        if (data.status === 'success') {
            let htmlOutput = '<div class="summary-paragraph" style="text-align: justify; line-height: 1.8;">';
            
            if (data.summary_with_probabilities && Array.isArray(data.summary_with_probabilities)) {
                // Join all sentences into one paragraph
                const paragraph = data.summary_with_probabilities.map(item => item.sentence.trim()).join(" ");
                htmlOutput += paragraph;
            }
            
            htmlOutput += '</div>';
            
            if (outputText) outputText.innerHTML = htmlOutput;
            if (summaryStats) {
                summaryStats.innerHTML = `
                    <p style="font-weight: 600; color: #667eea;">📊 சுருக்க விவரம்:</p>
                    <p>📈 மூல வாக்கியங்கள்: ${data.original_sentences}</p>
                    <p>📉 சுருக்க வாக்கியங்கள்: ${data.summary_with_probabilities ? data.summary_with_probabilities.length : 0}</p>
                `;
                summaryStats.style.display = "block";
            }
        } else if (data.error) {
            if (outputText) outputText.innerHTML = `<div class="error-message">❌ பிழை: ${data.error}</div>`;
        } else {
            if (outputText) outputText.innerHTML = `<div class="error-message">❌ பிழை: சுருக்கம் உருவாக்க முடியவில்லை</div>`;
        }
    } catch (error) {
        if (outputText) {
            outputText.innerHTML = `
                <div class="error-message">
                    <p>❌ சேவையுடன் இணைக்க முடியவில்லை</p>
                    <p>தயவு செய்து பின்வருவதை உறுதி செய்யவும்:</p>
                    <ol>
                        <li>Flask சேவை இயங்குகிறது (http://localhost:5000)</li>
                        <li>Stanza தமிழ் மாதிரி பதிவிறக்கப்பட்டுள்ளது</li>
                    </ol>
                    <p style="font-size: 12px; color: #666;">பிழை: ${error.message}</p>
                </div>
            `;
        }
        console.error('Summarization error:', error);
    }
}

function setUserName() {
    const user = JSON.parse(localStorage.getItem("user"));
    if (!user || !user.name) return;

    document.querySelectorAll("#userName").forEach((el) => {
        el.textContent = user.name;
    });
}

function setupTextInput() {
    const textInput = document.getElementById("textInput");
    if (textInput) {
        textInput.addEventListener("input", updateStats);
    }
}

function setupButtonEvents() {
    const clearBtn = document.getElementById("clearText");
    if (clearBtn) {
        clearBtn.addEventListener("click", function() {
            const textInput = document.getElementById("textInput");
            if (textInput) textInput.value = "";
            updateStats();
            const outputText = document.getElementById("outputText");
            if (outputText) outputText.innerText = "—";
        });
    }

    const copyBtn = document.getElementById("copyOutput");
    if (copyBtn) {
        copyBtn.addEventListener("click", async function() {
            const outputText = document.getElementById("outputText");
            if (!outputText) return;
            try {
                // Extract text without HTML tags but preserve structure
                const tempDiv = document.createElement("div");
                tempDiv.innerHTML = outputText.innerHTML;
                
                let textToCopy = "";
                // Get all text nodes and format appropriately
                const sentences = tempDiv.querySelectorAll(".sentence-item");
                if (sentences.length > 0) {
                    sentences.forEach((item) => {
                        const sentenceText = item.querySelector("div").innerText;
                        const probability = item.querySelector("small").innerText;
                        textToCopy += sentenceText + " (" + probability + ")\n";
                    });
                } else {
                    textToCopy = tempDiv.innerText || outputText.innerText;
                }
                
                await navigator.clipboard.writeText(textToCopy);
                this.innerHTML = "✅ நகலெடுக்கப்பட்டது!";
                setTimeout(() => { this.innerHTML = "📋 நகலெடு"; }, 2000);
            } catch (err) {
                alert("நகலெடுப்பு தோல்வியடைந்தது");
            }
        });
    }

    const checkBtn = document.getElementById("checkBtn");
    if (checkBtn) {
        checkBtn.addEventListener("click", checkGrammar);
    }

    const summarizeBtn = document.getElementById("summarizeBtn");
    if (summarizeBtn) {
        summarizeBtn.addEventListener("click", summarizeText);
    }

    const logoutBtns = document.querySelectorAll(".logout-btn");
    logoutBtns.forEach(btn => {
        btn.addEventListener("click", function() {
            if (confirm("நிச்சயமாக வெளியேற விரும்புகிறீர்களா?")) {
                localStorage.removeItem("loggedIn");
                localStorage.removeItem("currentUser");
                window.location.href = "login.html";
            }
        });
    });
}

function setupKeyboardToggle() {
    const keyboardSection = document.getElementById("keyboardSection");
    const toggleBtn = document.getElementById("toggleKeyboard");
    if (!keyboardSection || !toggleBtn) return;

    keyboardSection.style.display = "none";
    toggleBtn.addEventListener("click", function() {
        if (keyboardSection.style.display === "none") {
            keyboardSection.style.display = "block";
            this.innerHTML = "⌨️ விசைப்பலகை மறை";
        } else {
            keyboardSection.style.display = "none";
            this.innerHTML = "⌨️ விசைப்பலகை";
        }
    });
}

function setupProfilePage() {
    if (!window.location.pathname.includes("profile.html")) return;

    const user = JSON.parse(localStorage.getItem("user")) || {};
    const nameInput = document.getElementById("profileName");
    const emailInput = document.getElementById("profileEmail");
    const passwordInput = document.getElementById("profilePassword");
    const confirmInput = document.getElementById("profileConfirmPassword");
    const messageEl = document.getElementById("profileMessage");

    if (nameInput) nameInput.value = user.name || "";
    if (emailInput) emailInput.value = user.email || "";

    const saveBtn = document.getElementById("saveProfile");
    if (saveBtn) {
        saveBtn.addEventListener("click", function() {
            if (!nameInput) return;

            const newName = nameInput.value.trim();
            const newPassword = passwordInput ? passwordInput.value : "";
            const confirmPassword = confirmInput ? confirmInput.value : "";

            if (!newName) {
                if (messageEl) messageEl.textContent = "பெயர் கட்டாயம்";
                return;
            }

            if (newPassword || confirmPassword) {
                if (newPassword.length < 6) {
                    if (messageEl) messageEl.textContent = "புதிய கடவுச்சொல் குறைந்தது 6 எழுத்துகள்";
                    return;
                }
                if (newPassword !== confirmPassword) {
                    if (messageEl) messageEl.textContent = "கடவுச்சொற்கள் பொருந்தவில்லை";
                    return;
                }
                user.password = newPassword;
            }

            user.name = newName;
            localStorage.setItem("user", JSON.stringify(user));
            if (messageEl) messageEl.textContent = "சேமிக்கப்பட்டது!";
            setUserName();
        });
    }

    const cancelBtn = document.getElementById("cancelProfile");
    if (cancelBtn) {
        cancelBtn.addEventListener("click", function() {
            if (nameInput) nameInput.value = user.name || "";
            if (passwordInput) passwordInput.value = "";
            if (confirmInput) confirmInput.value = "";
            if (messageEl) messageEl.textContent = "மாற்றங்கள் ரத்து செய்யப்பட்டன";
        });
    }
}

function setupFileInput() {
    const fileInput = document.getElementById("fileInput");
    const fileUploadBtn = document.getElementById("fileUploadBtn");
    
    if (fileInput) {
        fileInput.addEventListener("change", function(event) {
            const file = event.target.files[0];
            if (!file) return;

            const reader = new FileReader();
            reader.onload = function(e) {
                const textInput = document.getElementById("textInput");
                if (textInput) {
                    textInput.value = e.target.result;
                    updateStats();
                    
                    // If on summary page, auto-summarize
                    if (window.location.pathname.includes("summary.html")) {
                        summarizeText();
                    }
                }
            };
            reader.readAsText(file);
        });
    }
    
    if (fileUploadBtn) {
        fileUploadBtn.addEventListener("click", function() {
            document.getElementById("fileInput").click();
        });
    }
}

function ensureAuthenticated() {
    const publicPages = ["login.html", "signup.html"];
    const currentPage = window.location.pathname.split("/").pop();
    const isLoggedIn = localStorage.getItem("loggedIn");

    if (!publicPages.includes(currentPage) && !isLoggedIn) {
        window.location.href = "login.html";
    }
}

function loadUserProfile() {
    const user = JSON.parse(localStorage.getItem("currentUser")) || JSON.parse(localStorage.getItem("user")) || {};
    
    // Update profile name
    const profileName = document.getElementById("profileName");
    if (profileName) {
        profileName.textContent = user.name || "பயனர்";
    }
    
    // Update profile email
    const profileEmail = document.getElementById("profileEmail");
    if (profileEmail) {
        profileEmail.textContent = user.email || "email@example.com";
    }
    
    // Update display name and email for profile page
    const displayName = document.getElementById("displayName");
    if (displayName) {
        displayName.textContent = user.name || "பயனர்";
    }
    
    const displayEmail = document.getElementById("displayEmail");
    if (displayEmail) {
        displayEmail.textContent = user.email || "email@example.com";
    }
    
    // Update avatar with initials or default gradient
    const userAvatar = document.getElementById("userAvatar");
    if (userAvatar) {
        // Create a canvas to draw avatar with initials
        const canvas = document.createElement("canvas");
        canvas.width = 50;
        canvas.height = 50;
        const ctx = canvas.getContext("2d");
        
        // Create gradient background
        const gradient = ctx.createLinearGradient(0, 0, 50, 50);
        gradient.addColorStop(0, "#667eea");
        gradient.addColorStop(1, "#764ba2");
        ctx.fillStyle = gradient;
        ctx.fillRect(0, 0, 50, 50);
        
        // Add initials
        const name = user.name || "User";
        const initials = name.split(" ").map(word => word[0]).join("").toUpperCase().slice(0, 2);
        
        ctx.fillStyle = "white";
        ctx.font = "bold 18px 'Segoe UI', 'Noto Sans Tamil'";
        ctx.textAlign = "center";
        ctx.textBaseline = "middle";
        ctx.fillText(initials || "U", 25, 25);
        
        userAvatar.src = canvas.toDataURL();
    }
    
    // Update userName for welcome message
    const userName = document.getElementById("userName");
    if (userName) {
        userName.textContent = user.name || "பயனர்";
    }
}

function setupProfileDropdown() {
    const profileSection = document.querySelector(".user-profile-section");
    if (!profileSection) return;

    profileSection.addEventListener("click", function(e) {
        // Prevent closing immediately if clicking inside actions (optional, but good for usability)
        if (e.target.closest(".profile-actions")) return;
        
        this.classList.toggle("active");
        e.stopPropagation();
    });

    // Close dropdown when clicking outside
    document.addEventListener("click", function() {
        profileSection.classList.remove("active");
    });
}

function init() {
    ensureAuthenticated();
    setUserName();
    loadUserProfile();
    setupTextInput();
    setupKeyboardToggle();
    setupButtonEvents();
    setupProfilePage();
    setupFileInput();
    setupProfileDropdown(); // Initialize dropdown
    if (document.getElementById("keyboard")) {
        renderKeyboard();
    }
    
    // Setup compression slider listener
    const compressionSlider = document.getElementById("compressionSlider");
    const compressionValue = document.getElementById("compressionValue");
    if (compressionSlider && compressionValue) {
        compressionSlider.addEventListener("input", function() {
            compressionValue.textContent = this.value;
        });
    }
}

init();
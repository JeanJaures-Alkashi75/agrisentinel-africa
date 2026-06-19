/* ===========================================================
   AgriSentinel Africa — Frontend logic
   =========================================================== */

const API = ""; // même origine (servi par Flask)

let selectedFile = null;

// -----------------------------------------------------------
// Init
// -----------------------------------------------------------

document.addEventListener("DOMContentLoaded", () => {
  initUpload();
  loadParcels();
  loadSensors();
  loadHealthMap();
  initVoiceAssistant();

  document.getElementById("analyzeBtn").addEventListener("click", runDiagnosis);
  document.getElementById("refreshSensors").addEventListener("click", () => {
    loadSensors();
    loadHealthMap();
  });
});

// -----------------------------------------------------------
// Upload d'image
// -----------------------------------------------------------

function initUpload() {
  const zone = document.getElementById("uploadZone");
  const input = document.getElementById("imageInput");
  const browseBtn = document.getElementById("browseBtn");
  const preview = document.getElementById("imagePreview");

  browseBtn.addEventListener("click", () => input.click());

  input.addEventListener("change", (e) => {
    if (e.target.files && e.target.files[0]) {
      handleFile(e.target.files[0]);
    }
  });

  ["dragover", "dragleave", "drop"].forEach((evt) => {
    zone.addEventListener(evt, (e) => {
      e.preventDefault();
      if (evt === "dragover") zone.classList.add("is-dragover");
      if (evt === "dragleave" || evt === "drop") zone.classList.remove("is-dragover");
    });
  });

  zone.addEventListener("drop", (e) => {
    const file = e.dataTransfer.files[0];
    if (file) handleFile(file);
  });

  function handleFile(file) {
    selectedFile = file;
    const reader = new FileReader();
    reader.onload = (e) => {
      preview.innerHTML = `<img src="${e.target.result}" alt="Aperçu de l'image importée">`;
    };
    reader.readAsDataURL(file);
    document.getElementById("analyzeBtn").disabled = false;
  }
}

// -----------------------------------------------------------
// Parcelles
// -----------------------------------------------------------

async function loadParcels() {
  try {
    const res = await fetch(`${API}/api/parcels`);
    const parcels = await res.json();
    const select = document.getElementById("parcelSelect");
    select.innerHTML = parcels
      .map((p) => `<option value="${p.id}">${p.name} — ${p.crop}</option>`)
      .join("");
  } catch (err) {
    console.error("Erreur chargement parcelles :", err);
  }
}

// -----------------------------------------------------------
// Diagnostic IA
// -----------------------------------------------------------

async function runDiagnosis() {
  if (!selectedFile) return;

  const btn = document.getElementById("analyzeBtn");
  btn.disabled = true;
  btn.textContent = "Analyse en cours…";

  const parcelId = document.getElementById("parcelSelect").value;

  const formData = new FormData();
  formData.append("image", selectedFile);
  formData.append("parcel_id", parcelId);

  try {
    const res = await fetch(`${API}/api/analyze-full`, {
      method: "POST",
      body: formData,
    });

    if (!res.ok) {
      const err = await res.json();
      throw new Error(err.error || "Erreur d'analyse");
    }

    const data = await res.json();
    renderResult(data);
  } catch (err) {
    alert("Erreur lors du diagnostic : " + err.message);
  } finally {
    btn.disabled = false;
    btn.textContent = "Lancer le diagnostic";
  }
}

function renderResult(data) {
  const { vision, fusion } = data;
  const box = document.getElementById("resultBox");
  box.hidden = false;

  // Badge de sévérité
  const badge = document.getElementById("severityBadge");
  badge.textContent = vision.severity === "aucune" ? "OK" : vision.severity.toUpperCase();
  badge.className = `severity-badge severity-badge--${vision.severity}`;

  // Label
  document.getElementById("diagnosisLabel").textContent = vision.diagnosis_label;

  // Confiance
  const pct = Math.round(vision.confidence * 100);
  document.getElementById("confidenceFill").style.width = `${pct}%`;
  document.getElementById("confidenceValue").textContent = `Confiance : ${pct}%`;

  // Recommandation (fusionnée si disponible)
  document.getElementById("recommendationText").textContent = fusion.final_recommendation;

  // Bloc fusion IoT
  const fusionBox = document.getElementById("fusionBox");
  fusionBox.hidden = false;

  const factorsList = document.getElementById("contributingFactors");
  factorsList.innerHTML = fusion.contributing_factors.map((f) => `<li>${f}</li>`).join("");

  const riskPill = document.getElementById("globalRiskPill");
  const riskLabels = {
    faible: "Risque global : faible",
    a_surveiller: "Risque global : à surveiller",
    critique: "Risque global : critique",
  };
  riskPill.textContent = riskLabels[fusion.global_risk_level] || fusion.global_risk_level;
  riskPill.className = `risk-pill risk-pill--${fusion.global_risk_level}`;

  // Stocke le texte pour l'assistant vocal
  box.dataset.speech =
    `Diagnostic : ${vision.diagnosis_label}. ` +
    `Niveau de sévérité : ${vision.severity}. ` +
    `${fusion.final_recommendation}`;
}

// Assistant vocal — lecture du diagnostic
document.addEventListener("click", (e) => {
  if (e.target.id === "speakBtn") {
    const box = document.getElementById("resultBox");
    speak(box.dataset.speech || "Aucun diagnostic disponible pour le moment.");
  }
});

function speak(text) {
  if (!("speechSynthesis" in window)) {
    alert("La synthèse vocale n'est pas disponible sur ce navigateur.");
    return;
  }
  const utterance = new SpeechSynthesisUtterance(text);
  utterance.lang = "fr-FR";
  utterance.rate = 0.95;
  window.speechSynthesis.cancel();
  window.speechSynthesis.speak(utterance);
}

// -----------------------------------------------------------
// Capteurs IoT
// -----------------------------------------------------------

async function loadSensors() {
  try {
    const res = await fetch(`${API}/api/sensors`);
    const sensors = await res.json();
    const grid = document.getElementById("sensorGrid");

    grid.innerHTML = sensors
      .map((s) => {
        const statusLabel = {
          saine: "Saine",
          a_surveiller: "À surveiller",
          critique: "Critique",
        }[s.status];

        return `
          <div class="sensor-card">
            <div class="sensor-card__name">${s.parcel_name}</div>
            <div class="sensor-card__crop">${s.crop}</div>
            <div class="sensor-card__reading"><span>Humidité sol</span><span>${s.soil_humidity_pct}%</span></div>
            <div class="sensor-card__reading"><span>Temp. air</span><span>${s.air_temperature_c}°C</span></div>
            <div class="sensor-card__reading"><span>Temp. sol</span><span>${s.soil_temperature_c}°C</span></div>
            <div class="sensor-card__reading"><span>pH du sol</span><span>${s.soil_ph}</span></div>
            <div class="sensor-card__reading"><span>Luminosité</span><span>${Math.round(s.luminosity_lux / 1000)}k lux</span></div>
            <div class="sensor-card__status sensor-card__status--${s.status}">${statusLabel}</div>
          </div>
        `;
      })
      .join("");
  } catch (err) {
    console.error("Erreur chargement capteurs :", err);
  }
}

// -----------------------------------------------------------
// Carte de santé (drone)
// -----------------------------------------------------------

async function loadHealthMap() {
  try {
    const res = await fetch(`${API}/api/health-map`);
    const parcels = await res.json();
    const map = document.getElementById("healthMap");

    map.innerHTML = parcels
      .map((p) => {
        const flagsLabel = {
          risque_fongique: "Risque fongique",
          stress_hydrique: "Stress hydrique",
          ph_non_optimal: "pH non optimal",
        };
        const flags = p.risk_flags.map((f) => flagsLabel[f] || f).join(" · ");

        return `
          <div class="plot plot--${p.status_color}">
            <div>
              <div class="plot__name">${p.parcel_name}</div>
              <div class="plot__crop">${p.crop}</div>
            </div>
            ${flags ? `<div class="plot__flags">${flags}</div>` : `<div class="plot__flags">Aucune alerte</div>`}
          </div>
        `;
      })
      .join("");
  } catch (err) {
    console.error("Erreur chargement carte de santé :", err);
  }
}

// -----------------------------------------------------------
// Assistant vocal — questions prédéfinies (démo) + langues
// -----------------------------------------------------------

const SUPPORTED_LANGUAGES = {
  fr: { name: "Français", available: true },
  dyu: { name: "Dioula", available: false },
  bci: { name: "Baoulé", available: false },
  bm: { name: "Bambara", available: false },
  wo: { name: "Wolof", available: false },
  ln: { name: "Lingala", available: false },
};

const QUESTIONS_FR = {
  jaunes: "Pourquoi mes feuilles deviennent jaunes ?",
  arroser: "Dois-je arroser aujourd'hui ?",
  risque: "Y a-t-il un risque sur mes parcelles ?",
};

const ANSWERS_FR = {
  jaunes:
    "Les données indiquent une possible carence en azote sur certaines parcelles. " +
    "Une vérification au sol est recommandée, et un apport en engrais azoté peut être envisagé.",
  arroser:
    "D'après les relevés actuels d'humidité du sol, l'irrigation n'est pas urgente sur la " +
    "majorité des parcelles. Vérifiez le panneau « Relevés en temps réel » pour le détail par parcelle.",
  risque:
    "La carte de santé agricole signale les parcelles en zone jaune ou rouge. " +
    "Consultez le panneau « État des parcelles » pour identifier celles nécessitant une inspection.",
};

function initVoiceAssistant() {
  const chips = document.querySelectorAll(".chip");
  const exchange = document.getElementById("voiceExchange");
  const questionEl = document.getElementById("voiceQuestion");
  const answerEl = document.getElementById("voiceAnswer");
  const langSelect = document.getElementById("languageSelect");
  const langNotice = document.getElementById("langNotice");
  const suggestions = document.getElementById("voiceSuggestions");

  function updateLanguageUI() {
    const lang = langSelect.value;
    const isAvailable = SUPPORTED_LANGUAGES[lang].available;

    langNotice.hidden = isAvailable;
    suggestions.style.opacity = isAvailable ? "1" : "0.45";
    suggestions.style.pointerEvents = isAvailable ? "auto" : "none";

    if (!isAvailable) {
      exchange.hidden = true;
    }
  }

  langSelect.addEventListener("change", updateLanguageUI);
  updateLanguageUI();

  chips.forEach((chip) => {
    chip.addEventListener("click", () => {
      // Démo fonctionnelle disponible uniquement en français pour le moment
      if (langSelect.value !== "fr") return;

      const key = chip.dataset.q;
      exchange.hidden = false;
      questionEl.textContent = `« ${QUESTIONS_FR[key]} »`;
      answerEl.textContent = ANSWERS_FR[key];
      speak(ANSWERS_FR[key]);
    });
  });
}

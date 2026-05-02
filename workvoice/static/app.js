let latestCompanies = [];
const DIMENSION_LABELS = {
  diversity: "🌈 Diversity",
  growth: "📈 Growth potential",
  wlb: "☕ Work-life balance",
  management: "🧑‍💼 Management style",
  interview: "🗣️ Interview experience"
};

function escapeHtml(text){
  return String(text).replaceAll("&","&amp;").replaceAll("<","&lt;").replaceAll(">","&gt;").replaceAll('"',"&quot;").replaceAll("'","&#039;");
}
function bindSliderValue(id){
  const input = document.getElementById(id);
  const valueEl = document.getElementById(id + "Value");
  if (!input || !valueEl) return;
  const sync = () => { valueEl.textContent = Number(input.value).toFixed(1); };
  input.addEventListener("input", sync);
  sync();
}
function bindAllSliders(){ ["diversity","growth","wlb","management","interview"].forEach(bindSliderValue); }

async function loadOptions(){
  const res = await fetch("/api/options");
  const data = await res.json();
  document.getElementById("companyCount").textContent = data.company_count;
  document.getElementById("reviewCount").textContent = data.review_count;
  const optionsHtml = data.companies.map(c => `<option value="${c.id}">${c.name}</option>`).join("");
  document.getElementById("companyId").innerHTML = optionsHtml;
  document.getElementById("compareA").innerHTML = optionsHtml;
  document.getElementById("compareB").innerHTML = optionsHtml;
  if (data.companies.length > 1) document.getElementById("compareB").value = data.companies[1].id;
}
function makeDimensionRows(scores){
  return Object.entries(scores).map(([key, value]) => `
    <div class="dimension-row">
      <div class="dimension-name">${DIMENSION_LABELS[key]}</div>
      <div class="bar-wrap"><div class="bar" style="width:${(value/5)*100}%"></div></div>
      <div class="value">${Number(value).toFixed(1)}</div>
    </div>
  `).join("");
}
function openReviewModal(companyId){
  const company = latestCompanies.find(item => item.id === companyId);
  if (!company) return;
  document.getElementById("modalTitle").textContent = company.name + " user evaluations";
  document.getElementById("modalSubtitle").textContent = `${company.review_count} review(s) · ${company.industry} · ${company.city}`;
  document.getElementById("modalBody").innerHTML = `
    <div class="summary"><strong>Summary:</strong> ${escapeHtml(company.summary)}</div>
    <div class="review-list">
      ${company.reviews.map((review, index) => `
        <article class="review-card">
          <div class="review-top">
            <div><div class="company">${escapeHtml(review.reviewer || "Anonymous user")}</div><div class="sub">Review ${index + 1}</div></div>
          </div>
          <div class="review-text">${escapeHtml(review.comment || "")}</div>
          <div class="dimension-list">${makeDimensionRows({
            diversity: review.diversity,
            growth: review.growth,
            wlb: review.wlb,
            management: review.management,
            interview: review.interview
          })}</div>
        </article>
      `).join("")}
    </div>
  `;
  document.getElementById("reviewModal").classList.remove("hidden");
}
function closeReviewModal(){ document.getElementById("reviewModal").classList.add("hidden"); }

async function renderCompanies(){
  const sortBy = document.getElementById("sortBy").value;
  const res = await fetch("/api/companies?sort_by=" + encodeURIComponent(sortBy));
  const data = await res.json();
  latestCompanies = data.results;
  document.getElementById("reviewCount").textContent = latestCompanies.reduce((sum, item) => sum + item.review_count, 0);
  document.getElementById("companyCards").innerHTML = latestCompanies.map(company => `
    <article class="company-card">
      <div class="row">
        <div><div class="company">${company.name}</div><div class="sub">${company.industry} · ${company.city}</div></div>
        <div class="sub">${company.review_count} reviews</div>
      </div>
      <div class="score-row">
        <div class="score">${company.overall.toFixed(1)} <span class="sub">overall</span></div>
        <div class="mini-badge">⭐ scorecard</div>
      </div>
      <div class="summary">${escapeHtml(company.summary)}</div>
      <div class="dimension-list">${makeDimensionRows(company.scores)}</div>
      <div class="pills">
        <span class="pill label-pill">🏆 Strongest: ${escapeHtml(company.strongest_dimension)}</span>
        <span class="pill">⚠️ Weakest: ${escapeHtml(company.weakest_dimension)}</span>
      </div>
      <div class="quick-tag-row">
        ${company.quick_tags.map(tag => `<span class="quick-tag">${escapeHtml(tag)}</span>`).join("")}
      </div>
      <div class="pills">
        ${company.highlights.map(item => `<span class="pill label-pill">✅ ${escapeHtml(item)}</span>`).join("")}
        ${company.concerns.map(item => `<span class="pill">⚠️ ${escapeHtml(item)}</span>`).join("")}
      </div>
      <div class="card-actions"><button class="secondary-btn" onclick="openReviewModal('${company.id}')">View reviews</button></div>
    </article>
  `).join("");
}

function comparisonCard(company){
  return `
    <article class="compare-card">
      <div class="company">${escapeHtml(company.name)}</div>
      <div class="sub">${escapeHtml(company.industry)} · ${escapeHtml(company.city)}</div>
      <div class="score-row">
        <div class="score">${Number(company.overall).toFixed(1)} <span class="sub">overall</span></div>
        <div class="mini-badge">⚖️ compare</div>
      </div>
      <div class="dimension-list">${makeDimensionRows(company.scores)}</div>
      <div class="quick-tag-row">
        ${company.quick_tags.map(tag => `<span class="quick-tag">${escapeHtml(tag)}</span>`).join("")}
      </div>
      <div class="summary">${escapeHtml(company.summary)}</div>
    </article>
  `;
}

async function renderComparison(){
  const companyA = document.getElementById("compareA").value;
  const companyB = document.getElementById("compareB").value;
  const res = await fetch("/api/compare?company_a=" + encodeURIComponent(companyA) + "&company_b=" + encodeURIComponent(companyB));
  const data = await res.json();
  const target = document.getElementById("compareResult");
  if (!res.ok) {
    target.innerHTML = `<div class="form-message">${escapeHtml(data.error || "Comparison failed.")}</div>`;
    return;
  }
  target.innerHTML = `<div class="compare-cards">${comparisonCard(data.company_a)}${comparisonCard(data.company_b)}</div>`;
}

async function submitReview(event){
  event.preventDefault();
  const payload = {
    companyId: document.getElementById("companyId").value,
    reviewer: document.getElementById("reviewer").value,
    diversity: document.getElementById("diversity").value,
    growth: document.getElementById("growth").value,
    wlb: document.getElementById("wlb").value,
    management: document.getElementById("management").value,
    interview: document.getElementById("interview").value,
    comment: document.getElementById("comment").value
  };
  const res = await fetch("/api/reviews", { method: "POST", headers: {"Content-Type": "application/json"}, body: JSON.stringify(payload) });
  const data = await res.json();
  const msg = document.getElementById("formMessage");
  if (res.ok) {
    msg.textContent = data.message;
    document.getElementById("reviewForm").reset();
    ["diversity","growth","wlb","management","interview"].forEach(id => { const el = document.getElementById(id); if (el) el.value = "3.0"; });
    bindAllSliders();
    await renderCompanies();
    await renderComparison();
  } else {
    msg.textContent = data.error || "Failed to submit review.";
  }
}

document.getElementById("reviewForm").addEventListener("submit", submitReview);
document.getElementById("sortBy").addEventListener("change", renderCompanies);
document.getElementById("compareBtn").addEventListener("click", renderComparison);
document.getElementById("closeModalBtn").addEventListener("click", closeReviewModal);
document.getElementById("reviewModal").addEventListener("click", (event) => { if (event.target.id === "reviewModal") closeReviewModal(); });

loadOptions().then(() => { bindAllSliders(); renderCompanies(); renderComparison(); });
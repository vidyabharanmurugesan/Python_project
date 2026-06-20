const calcBtn = document.getElementById('calc');
const dobDay = document.getElementById('dob_day');
const dobMonth = document.getElementById('dob_month');
const dobYear = document.getElementById('dob_year');
const dobTime = document.getElementById('dob_time');
const out = document.getElementById('result');

function animateValue(el, start, end, duration) {
  const range = end - start;
  const startTime = performance.now();
  function step(now) {
    const progress = Math.min((now - startTime) / duration, 1);
    const value = Math.floor(start + range * progress);
    el.textContent = value;
    if (progress < 1) requestAnimationFrame(step);
    else el.textContent = end;
  }
  requestAnimationFrame(step);
}

calcBtn.addEventListener('click', () => {
  const day = (dobDay && dobDay.value || '').trim();
  const month = (dobMonth && dobMonth.value || '').trim();
  const year = (dobYear && dobYear.value || '').trim();
  const time = (dobTime && dobTime.value || '').trim();
  let dob = '';
  out.classList.remove('show');
  // prefer manual typed fields
  if (year && month && day) {
    // basic numeric validation
    if (!/^\d{1,4}$/.test(year) || !/^\d{1,2}$/.test(month) || !/^\d{1,2}$/.test(day)) {
      out.textContent = 'Please enter numeric values: DD MM YYYY.'; return;
    }
    const y = year.padStart(4,'0');
    const m = month.padStart(2,'0');
    const d = day.padStart(2,'0');
    dob = `${y}-${m}-${d}`;
  }
  if (!dob) { out.textContent = 'Please enter your date of birth (DD MM YYYY).'; return; }

  eel.calculate_age(dob)(function(res) {
    if (res.error) { out.textContent = res.error; return; }
    out.innerHTML = `
      <span class="num years">0</span> years,
      <span class="num months">0</span> months,
      <span class="num days">0</span> days
    `;
    const yearsEl = out.querySelector('.years');
    const monthsEl = out.querySelector('.months');
    const daysEl = out.querySelector('.days');
    // Animate counts with small stagger
    animateValue(yearsEl, 0, res.years, 900);
    setTimeout(() => animateValue(monthsEl, 0, res.months, 700), 120);
    setTimeout(() => animateValue(daysEl, 0, res.days, 600), 220);
    setTimeout(() => out.classList.add('show'), 80);
  });
});


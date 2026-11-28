/**
 * auth.js — Login & Register page logic
 */

// ─── Backend connectivity check ───────────────────────────────────────────────
// Run on login/register pages so the user gets an early warning if Flask is down.
async function checkBackend() {
  const pages = ['login.html', 'register.html'];
  const current = location.pathname.split('/').pop();
  if (!pages.includes(current)) return;

  try {
    await Api.get('/api/health');
    document.getElementById('backend-warning')?.remove();
  } catch {
    if (document.getElementById('backend-warning')) return;

    const warn = document.createElement('div');
    warn.id = 'backend-warning';
    warn.className = 'alert alert-warning';
    warn.style.cssText = 'margin-bottom:16px;';
    warn.setAttribute('role', 'status');

    const message = document.createElement('span');
    message.textContent = 'We could not connect to the account service. Start the Flask app with start.bat from the project folder, then refresh this page.';
    warn.appendChild(message);

    const card = document.querySelector('.auth-card');
    if (card) card.insertBefore(warn, card.firstChild);
  }
}

checkBackend();

// The login and register forms stay available even when a token is saved, so
// users can always sign in as a different account instead of being redirected.

// ─── Password toggle ──────────────────────────────────────────────────────────

document.querySelectorAll('.password-toggle').forEach(btn => {
  btn.addEventListener('click', () => {
    const input = btn.closest('.input-icon-wrap').querySelector('input');
    const isText = input.type === 'text';
    input.type = isText ? 'password' : 'text';
    btn.textContent = isText ? '👁' : '🙈';
  });
});

// ─── Password strength meter (register page only) ────────────────────────────

const pwdInput     = document.getElementById('password');
const strengthFill = document.getElementById('strength-fill');
const strengthLbl  = document.getElementById('strength-label');

if (pwdInput && strengthFill) {
  pwdInput.addEventListener('input', () => {
    const val   = pwdInput.value;
    const score = calcStrength(val);
    const map   = [
      { pct: 0,   color: 'var(--border)',  label: 'Enter a password' },
      { pct: 20,  color: 'var(--red)',     label: 'Very weak' },
      { pct: 40,  color: 'var(--red)',     label: 'Weak' },
      { pct: 60,  color: 'var(--yellow)',  label: 'Fair' },
      { pct: 80,  color: 'var(--green)',   label: 'Strong' },
      { pct: 100, color: 'var(--green)',   label: 'Very strong' },
    ];
    const entry = map[score];
    strengthFill.style.width      = `${entry.pct}%`;
    strengthFill.style.background = entry.color;
    if (strengthLbl) strengthLbl.textContent = entry.label;
  });
}

function calcStrength(pwd) {
  if (!pwd) return 0;
  let score = 1;
  if (pwd.length >= 8)  score++;
  if (pwd.length >= 12) score++;
  if (/[A-Z]/.test(pwd) && /[a-z]/.test(pwd)) score++;
  if (/[0-9]/.test(pwd)) score++;
  if (/[^A-Za-z0-9]/.test(pwd)) score++;
  return Math.min(score, 5);
}

// ─── Login form ───────────────────────────────────────────────────────────────

const loginForm = document.getElementById('login-form');
if (loginForm) {
  loginForm.addEventListener('submit', async e => {
    e.preventDefault();
    const btn     = document.getElementById('login-btn');
    const errWrap = document.getElementById('login-error');
    const errMsg  = document.getElementById('login-error-msg');

    const identifier = document.getElementById('email').value.trim();
    const password   = document.getElementById('password').value;

    // Client-side validation
    if (!identifier || !password) {
      errMsg.textContent = 'Please fill in all fields.';
      errWrap.classList.remove('hidden');
      return;
    }

    setLoading(btn, true, 'Signing in...');
    errWrap.classList.add('hidden');

    try {
      const data = await Api.post('/api/auth/login', { email: identifier, password });
      Storage.set('user', data.user);
      Storage.set('token', data.token);
      setLoading(btn, false, 'Sign In');
      showToast('Welcome back!', 'success');
      const dest = nextPage('dashboard.html');
      setTimeout(() => { location.href = dest; }, 600);
    } catch (err) {
      // Distinguish network errors from API errors
      const msg = err.network
        ? 'We could not connect to the account service. Start the Flask app and try again.'
        : (err.message || 'Invalid email/username or password.');
      errMsg.textContent = msg;
      errWrap.classList.remove('hidden');
    } finally {
      // Always re-enable, even if an unexpected error occurs.
      setLoading(btn, false, 'Sign In');
    }
  });
}

// ─── Register form ────────────────────────────────────────────────────────────

const registerForm = document.getElementById('register-form');
if (registerForm) {
  registerForm.addEventListener('submit', async e => {
    e.preventDefault();
    const btn     = document.getElementById('register-btn');
    const errWrap = document.getElementById('register-error');
    const errMsg  = document.getElementById('register-error-msg');

    const firstName = document.getElementById('first-name').value.trim();
    const username  = document.getElementById('username').value.trim();
    const email     = document.getElementById('email').value.trim();
    const password  = document.getElementById('password').value;
    const confirm   = document.getElementById('confirm-password').value;
    const terms     = document.getElementById('terms').checked;

    errWrap.classList.add('hidden');

    if (!firstName || !username || !email || !password) {
      errMsg.textContent = 'Please fill in all required fields.';
      errWrap.classList.remove('hidden'); return;
    }
    if (password !== confirm) {
      errMsg.textContent = 'Passwords do not match.';
      errWrap.classList.remove('hidden'); return;
    }
    if (password.length < 8) {
      errMsg.textContent = 'Password must be at least 8 characters.';
      errWrap.classList.remove('hidden'); return;
    }
    if (!terms) {
      errMsg.textContent = 'You must accept the Terms of Service.';
      errWrap.classList.remove('hidden'); return;
    }

    setLoading(btn, true, 'Creating account...');

    try {
      const data = await Api.post('/api/auth/register', {
        first_name: firstName,
        username, email, password
      });
      Storage.set('user', data.user);
      Storage.set('token', data.token);
      setLoading(btn, false, 'Create Account');
      showToast('Account created! Welcome 🎉', 'success');
      const dest = nextPage('judge.html');
      setTimeout(() => { location.href = dest; }, 600);
    } catch (err) {
      const msg = err.network
        ? 'We could not connect to the account service. Start the Flask app and try again.'
        : (err.message || 'Registration failed. Try again.');
      errMsg.textContent = msg;
      errWrap.classList.remove('hidden');
    } finally {
      setLoading(btn, false, 'Create Account');
    }
  });
}

// ─── Helpers ──────────────────────────────────────────────────────────────────

function setLoading(btn, loading, text) {
  btn.disabled = loading;
  btn.innerHTML = loading
    ? `<div class="spinner" style="margin:0 auto;"></div>`
    : text;
}

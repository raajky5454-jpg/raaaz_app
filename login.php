<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1" />
  <title>Login - BDG999</title>
  <link rel="stylesheet" href="assets/style.css" />
  <style>
    /* Yellow full-screen auth style (override small bits) */
    body{margin:0;background:#F6D23A;font-family:Inter,system-ui,Arial;color:#102027;-webkit-font-smoothing:antialiased;}
    .wrap{min-height:100vh;display:flex;flex-direction:column}
    .topbar{padding:18px 16px;display:flex;align-items:center;justify-content:space-between}
    .logo{display:flex;align-items:center;gap:10px}
    .logo .circle{width:44px;height:44px;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center;font-weight:800;color:#102027}
    .brand{font-weight:800;font-size:18px;color:#102027}
    .auth-panel{flex:1;display:flex;align-items:flex-start;justify-content:center;padding:22px 16px}
    .card{width:100%;max-width:420px;background:#fff;border-radius:16px;padding:20px;box-shadow:0 8px 30px rgba(0,0,0,0.08)}
    .card h1{margin:0 0 12px;font-size:20px;color:#102027}
    .field{margin-bottom:12px}
    .field label{display:block;font-size:13px;color:#0f2430;margin-bottom:8px}
    input[type="tel"],input[type="password"]{width:100%;padding:12px 14px;border-radius:10px;border:1px solid #f0e7c2;background:#fff}
    .btn-primary{width:100%;padding:12px;border-radius:24px;border:none;background:linear-gradient(90deg,#F6D23A,#f2c33d);font-weight:800;color:#102027;font-size:16px;cursor:pointer}
    .muted{font-size:13px;color:#6b6b6b;margin-top:10px;text-align:center}
    .secondary{margin-top:12px;display:flex;justify-content:center}
    .link{color:#F6D23A;background:#fff;padding:10px 18px;border-radius:22px;border:1px solid rgba(16,32,39,0.06);text-decoration:none}
    .bottom-note{padding:16px;text-align:center;font-size:13px;color:#102027}
    @media(max-width:420px){.card{padding:16px;border-radius:14px}}
  </style>
</head>
<body>
  <div class="wrap">
    <header class="topbar">
      <div class="logo">
        <div class="circle">BDG</div>
        <div class="brand">BDG999</div>
      </div>
      <div><a href="register.html" style="color:#102027;text-decoration:none;font-weight:700">Register</a></div>
    </header>

    <div class="auth-panel">
      <div class="card" role="form" aria-label="Login form">
        <h1>Login</h1>

        <form id="loginForm">
          <div class="field">
            <label>Phone number</label>
            <input type="tel" name="user" placeholder="+91 9876543210" required inputmode="tel">
          </div>

          <div class="field">
            <label>Password</label>
            <input type="password" name="pass" placeholder="Enter your password" required>
          </div>

          <button type="submit" class="btn-primary">Login</button>
        </form>

        <div class="muted">Demo admin: <strong>admin</strong> / <strong>raaz1234</strong></div>

        <div class="secondary" style="margin-top:14px">
          <a class="link" href="#" onclick="alert('Forgot password flow not implemented in demo')">Forgot Password?</a>
        </div>

      </div>
    </div>

    <div class="bottom-note">
      Don't have an account? <a href="register.html" style="color:#102027;font-weight:700;text-decoration:underline">Register</a>
    </div>
  </div>

  <script src="assets/app.js"></script>
</body>
</html>
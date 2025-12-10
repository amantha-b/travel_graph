import streamlit as st
from streamlit.components.v1 import html  # 👈 add this import

# ------------ PAGE CONFIG ------------
st.set_page_config(
    page_title="Global Settings",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ------------ HTML + CSS ------------
page_html = """
<!DOCTYPE html>
<html>
<head>
<style>
/* Overall page */
body {
    margin: 0;
    padding: 0;
    background-color: #EEF3FF;
    font-family: system-ui, -apple-system, BlinkMacSystemFont, "SF Pro Text",
                 "Segoe UI", sans-serif;
}
.gs-root {
    max-width: 1150px;
    margin: 40px auto 40px auto;
    padding: 0 16px;
    color: #0F172A;
}

/* Top bar */
.gs-topbar-row {
    display: flex;
    justify-content: flex-end;
    align-items: center;
    margin-bottom: 16px;
}
.gs-top-link {
    margin-right: 24px;
    font-size: 14px;
    color: #4B5563;
    cursor: pointer;
}
.gs-logout-btn {
    padding: 10px 22px;
    border-radius: 999px;
    border: none;
    background: #2563EB;
    color: white;
    font-size: 14px;
    font-weight: 500;
    box-shadow: 0 18px 45px rgba(37, 99, 235, 0.35);
    cursor: pointer;
}

/* Header */
.gs-header { margin-bottom: 24px; }
.gs-title {
    font-size: 28px;
    font-weight: 700;
    margin-bottom: 4px;
}
.gs-subtitle {
    font-size: 14px;
    color: #6B7280;
}

/* Grid */
.gs-grid {
    display: grid;
    grid-template-columns: 2fr 1.4fr;
    column-gap: 24px;
}

/* Base card */
.gs-card {
    background: #F5F7FF;
    border-radius: 16px;
    padding: 20px 24px;
    box-shadow: 0 18px 40px rgba(15, 23, 42, 0.07);
    margin-bottom: 18px;
}
.gs-section-title {
    font-size: 16px;
    font-weight: 600;
    margin-bottom: 4px;
}
.gs-section-subtitle {
    font-size: 13px;
    color: #6B7280;
    margin-bottom: 16px;
}

/* Pills */
.gs-toggle-row {
    display: flex;
    align-items: center;
    gap: 8px;
    margin-top: 8px;
}
.gs-pill-group {
    display: inline-flex;
    padding: 3px;
    border-radius: 999px;
    background: #E5EDFF;
}
.gs-pill {
    padding: 6px 14px;
    font-size: 13px;
    border-radius: 999px;
    border: none;
    background: transparent;
    color: #4B5563;
    cursor: pointer;
}
.gs-pill--active {
    background: white;
    color: #2563EB;
    font-weight: 600;
}

/* Switch rows */
.gs-switch-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-top: 12px;
}
.gs-switch-label {
    font-size: 14px;
    color: #111827;
}
.gs-switch {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    font-size: 13px;
    color: #6B7280;
}
.gs-switch-pill {
    width: 44px;
    height: 24px;
    border-radius: 999px;
    background: #2563EB;
    position: relative;
}
.gs-switch-knob {
    width: 18px;
    height: 18px;
    border-radius: 999px;
    background: white;
    position: absolute;
    top: 3px;
    right: 3px;
}

/* Profile preview */
.gs-profile-row {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    margin-top: 8px;
}
.gs-profile-info {
    display: flex;
    gap: 12px;
    align-items: center;
}
.gs-avatar {
    width: 52px;
    height: 52px;
    border-radius: 999px;
    background: linear-gradient(135deg, #F97316, #EC4899);
}
.gs-profile-meta { display: flex; flex-direction: column; }
.gs-profile-name {
    font-size: 15px;
    font-weight: 600;
}
.gs-profile-email {
    font-size: 13px;
    color: #6B7280;
}
.gs-edit-link {
    font-size: 14px;
    color: #2563EB;
    cursor: pointer;
}
.gs-tag-row {
    margin-top: 16px;
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
}
.gs-tag {
    padding: 5px 10px;
    border-radius: 999px;
    background: white;
    font-size: 12px;
    color: #4B5563;
}

/* Session card */
.gs-session-title {
    font-size: 16px;
    font-weight: 600;
    margin-bottom: 4px;
}
.gs-session-subtitle {
    font-size: 13px;
    color: #6B7280;
    margin-bottom: 12px;
}
.gs-signout-btn {
    margin-top: 12px;
    padding: 9px 18px;
    border-radius: 999px;
    border: none;
    background: white;
    font-size: 13px;
    font-weight: 500;
    color: #2563EB;
    cursor: pointer;
}

/* Footer */
.gs-footer {
    margin-top: 24px;
    font-size: 12px;
    color: #9CA3AF;
    text-align: center;
}
</style>
</head>

<body>
<div class="gs-root">

  <!-- TOP BAR -->
  <div class="gs-topbar-row">
    <div class="gs-top-link">Back to app</div>
    <button class="gs-logout-btn">Logout</button>
  </div>

  <!-- HEADER -->
  <div class="gs-header">
    <div class="gs-title">Global Settings</div>
    <div class="gs-subtitle">
      Adjust appearance, accessibility, and profile preferences for your travel assistant.
    </div>
  </div>

  <!-- MAIN GRID -->
  <div class="gs-grid">

    <!-- LEFT -->
    <div>
      <div class="gs-card">
        <div class="gs-section-title">Appearance</div>
        <div class="gs-section-subtitle">
          Switch between light and dark themes.
        </div>

        <div class="gs-section-title" style="font-size:14px; margin-top:4px;">Theme mode</div>
        <div class="gs-section-subtitle">
          Choose how the interface looks.
        </div>

        <div class="gs-toggle-row">
          <div class="gs-pill-group">
            <button class="gs-pill">Light</button>
            <button class="gs-pill gs-pill--active">Dark</button>
          </div>
        </div>
      </div>

      <div class="gs-card">
        <div class="gs-section-title">Accessibility</div>
        <div class="gs-section-subtitle">
          Make the interface more comfortable for you.
        </div>

        <div style="margin-top:8px;">
          <div class="gs-section-title" style="font-size:14px;">Text size</div>
          <div class="gs-section-subtitle">
            Adjust the base size of text in the app.
          </div>

          <div class="gs-toggle-row">
            <div class="gs-pill-group">
              <button class="gs-pill">Small</button>
              <button class="gs-pill gs-pill--active">Default</button>
              <button class="gs-pill">Large</button>
            </div>
          </div>
        </div>

        <div class="gs-switch-row" style="margin-top:20px;">
          <div class="gs-switch-label">High contrast</div>
          <div class="gs-switch">
            <div class="gs-switch-pill">
              <div class="gs-switch-knob"></div>
            </div>
            <span>On</span>
          </div>
        </div>

        <div class="gs-switch-row" style="margin-top:16px;">
          <div class="gs-switch-label">Reduce motion</div>
          <div class="gs-switch">
            <div class="gs-switch-pill">
              <div class="gs-switch-knob"></div>
            </div>
            <span>On</span>
          </div>
        </div>
      </div>
    </div>

    <!-- RIGHT -->
    <div>
      <div class="gs-card">
        <div class="gs-section-title">Profile preview</div>
        <div class="gs-section-subtitle">
          This is how your account appears across the app.
        </div>

        <div class="gs-profile-row">
          <div class="gs-profile-info">
            <div class="gs-avatar"></div>
            <div class="gs-profile-meta">
              <div class="gs-profile-name">team odyssey</div>
              <div class="gs-profile-email">test@gmail.com</div>
            </div>
          </div>
          <div class="gs-edit-link">Edit profile</div>
        </div>

        <div class="gs-tag-row">
          <div class="gs-tag">Traveler</div>
          <div class="gs-tag">USA</div>
          <div class="gs-tag">Solo trips</div>
          <div class="gs-tag">Food &amp; culture</div>
        </div>
      </div>

      <div class="gs-card">
        <div class="gs-session-title">Session</div>
        <div class="gs-session-subtitle">
          Manage your current login.
        </div>

        <div class="gs-section-title" style="font-size:14px;">Dark mode shortcut</div>
        <div class="gs-session-subtitle" style="margin-bottom:8px;">
          Use this toggle from the top-right of any page.
        </div>

        <button class="gs-signout-btn">Sign out of this device</button>
      </div>
    </div>

  </div>

  <div class="gs-footer">
    Version 1.0 · Travel recommendations preview
  </div>

</div>
</body>
</html>
"""

# 🔥 RENDER RAW HTML (NOT MARKDOWN)
html(page_html, height=750, scrolling=False)

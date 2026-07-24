#!/usr/bin/env python3
"""
tools/webapp.py — TAB Rework Diagnostic Web Interface

Run:  python3 tools/webapp.py
Open: http://localhost:5000
"""

import os, sys, csv, json, tempfile, subprocess, uuid
from pathlib import Path
from flask import Flask, render_template_string, request, Response

# Temporary store: job_id → {"script_tmp": path, "output_tmp": path, "base": str, "family": str}
_JOBS: dict = {}

ROOT = Path(__file__).parent.parent.parent  # diagnostic/tools/ -> diagnostic/ -> TAB-Project/
app = Flask(__name__)


def load_scripts():
    scripts = []
    try:
        with open(ROOT / "data" / "status.csv", newline="", encoding="utf-8-sig") as f:
            for row in csv.DictReader(f):
                length = row.get("length", "").strip().lower()
                if length == "short":
                    continue
                scripts.append({
                    "code":       row.get("script_code", "").strip(),
                    "base":       row.get("base_id", "").strip(),
                    "family":     row.get("q1_family", "").strip(),
                    "cpi":        row.get("cpi", "").strip(),
                    "verdict":    row.get("verdict", "").strip(),
                    "confidence": row.get("confidence", "").strip(),
                    "coded":      row.get("coding_status", "").strip() == "lens_complete_verified",
                })
    except Exception as e:
        print(f"Warning: could not load status.csv: {e}")
    return sorted(scripts, key=lambda x: x["code"])


HTML = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>TAB Rework Diagnostic</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>
  *, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

  :root {
    --bg:        #0d0f1a;
    --surface:   #13162b;
    --card:      #1a1e35;
    --border:    #252840;
    --border2:   #2e3260;
    --accent:    #7c6fff;
    --accent2:   #5b4fff;
    --text:      #e2e8f0;
    --muted:     #8892a4;
    --dim:       #4a5168;
    --green:     #22c55e;
    --amber:     #f59e0b;
    --red:       #ef4444;
    --blue:      #3b82f6;
    --purple:    #a855f7;
    --font:      'Inter', system-ui, sans-serif;
    --mono:      'JetBrains Mono', 'Fira Code', monospace;
  }

  html, body { height: 100%; }
  body {
    font-family: var(--font);
    background: var(--bg);
    color: var(--text);
    display: flex;
    flex-direction: column;
    min-height: 100vh;
    font-size: 14px;
    line-height: 1.6;
  }

  /* ── Header ── */
  header {
    background: var(--surface);
    border-bottom: 1px solid var(--border);
    padding: 0 32px;
    height: 60px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-shrink: 0;
    position: sticky; top: 0; z-index: 100;
  }
  .logo { display: flex; align-items: center; gap: 10px; }
  .logo-dot {
    width: 10px; height: 10px; border-radius: 50%;
    background: var(--accent); box-shadow: 0 0 8px var(--accent);
  }
  .logo-text { font-size: 15px; font-weight: 600; letter-spacing: 0.01em; }
  .logo-sub { font-size: 11px; color: var(--muted); margin-left: 4px; font-weight: 400; }
  .header-right { display: flex; align-items: center; gap: 16px; }
  .key-status {
    display: flex; align-items: center; gap: 6px;
    font-size: 11px; color: var(--muted);
    background: var(--card); padding: 4px 10px; border-radius: 20px;
    border: 1px solid var(--border);
  }
  .key-dot { width: 6px; height: 6px; border-radius: 50%; background: var(--green); }

  /* ── Layout ── */
  .app { display: flex; flex: 1; overflow: hidden; }

  /* ── Sidebar ── */
  aside {
    width: 300px; min-width: 300px;
    background: var(--surface);
    border-right: 1px solid var(--border);
    display: flex; flex-direction: column;
    overflow: hidden;
  }
  .sidebar-header {
    padding: 20px 20px 12px;
    border-bottom: 1px solid var(--border);
    flex-shrink: 0;
  }
  .sidebar-title { font-size: 11px; font-weight: 600; color: var(--muted); text-transform: uppercase; letter-spacing: 0.08em; margin-bottom: 10px; }
  .search-box {
    width: 100%;
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 8px 12px;
    color: var(--text);
    font-family: var(--mono);
    font-size: 12px;
    outline: none;
    transition: border-color 0.2s;
  }
  .search-box:focus { border-color: var(--accent); }
  .search-box::placeholder { color: var(--dim); }
  .filter-row { display: flex; gap: 6px; margin-top: 8px; }
  .filter-btn {
    font-size: 10px; padding: 3px 8px; border-radius: 12px;
    border: 1px solid var(--border); background: transparent;
    color: var(--muted); cursor: pointer; transition: all 0.15s;
    font-family: var(--font);
  }
  .filter-btn.active { border-color: var(--accent); color: var(--accent); background: rgba(124,111,255,0.1); }

  /* ── Tabs ── */
  .tab-row { display: flex; gap: 0; border-bottom: 1px solid var(--border); flex-shrink: 0; }
  .tab-btn {
    flex: 1; padding: 10px; font-size: 12px; font-weight: 500;
    border: none; background: transparent; color: var(--muted);
    cursor: pointer; font-family: var(--font);
    border-bottom: 2px solid transparent; margin-bottom: -1px;
    transition: all 0.15s;
  }
  .tab-btn.active { color: var(--accent); border-bottom-color: var(--accent); }
  .tab-panel { display: none; flex: 1; flex-direction: column; overflow: hidden; }
  .tab-panel.active { display: flex; }

  /* ── New Script form ── */
  .new-script-form { flex: 1; overflow-y: auto; padding: 14px; display: flex; flex-direction: column; gap: 12px; }
  .form-label { font-size: 10px; font-weight: 600; color: var(--muted); text-transform: uppercase; letter-spacing: 0.07em; margin-bottom: 5px; }
  .form-select, .form-input {
    width: 100%; background: var(--card); border: 1px solid var(--border);
    border-radius: 8px; padding: 8px 10px; color: var(--text);
    font-family: var(--font); font-size: 12px; outline: none; transition: border-color 0.2s;
  }
  .form-select:focus, .form-input:focus { border-color: var(--accent); }
  .form-select option { background: var(--card); }
  .script-textarea {
    width: 100%; background: var(--card); border: 1px solid var(--border);
    border-radius: 8px; padding: 10px 12px; color: var(--text);
    font-family: var(--mono); font-size: 11px; outline: none;
    resize: vertical; min-height: 160px; line-height: 1.6;
    transition: border-color 0.2s;
  }
  .script-textarea:focus { border-color: var(--accent); }
  .script-textarea::placeholder { color: var(--dim); }
  .upload-btn {
    width: 100%; padding: 8px; border-radius: 8px;
    border: 1px dashed var(--border); background: transparent;
    color: var(--muted); font-size: 12px; cursor: pointer;
    font-family: var(--font); transition: all 0.15s; text-align: center;
  }
  .upload-btn:hover { border-color: var(--accent); color: var(--accent); }
  .char-count { font-size: 10px; color: var(--dim); text-align: right; }
  .new-run-btn {
    width: 100%; background: var(--accent); color: white;
    border: none; border-radius: 10px; padding: 11px;
    font-size: 13px; font-weight: 600; cursor: pointer;
    font-family: var(--font); transition: all 0.2s;
  }
  .new-run-btn:hover { background: var(--accent2); }
  .new-run-btn:disabled { opacity: 0.5; cursor: not-allowed; }

  .script-list { flex: 1; overflow-y: auto; padding: 8px; }
  .script-list::-webkit-scrollbar { width: 4px; }
  .script-list::-webkit-scrollbar-track { background: transparent; }
  .script-list::-webkit-scrollbar-thumb { background: var(--border2); border-radius: 2px; }
  .script-item {
    padding: 10px 12px; border-radius: 8px; cursor: pointer;
    border: 1px solid transparent;
    transition: all 0.15s; margin-bottom: 2px;
    display: flex; flex-direction: column; gap: 3px;
  }
  .script-item:hover { background: var(--card); border-color: var(--border); }
  .script-item.selected { background: rgba(124,111,255,0.12); border-color: var(--accent); }
  .script-code { font-family: var(--mono); font-size: 12px; font-weight: 500; }
  .script-meta { display: flex; gap: 6px; align-items: center; flex-wrap: wrap; }
  .tag {
    font-size: 9px; padding: 1px 6px; border-radius: 10px;
    font-weight: 600; letter-spacing: 0.04em; text-transform: uppercase;
  }
  .tag-base { background: rgba(59,130,246,0.15); color: #60a5fa; }
  .tag-coded { background: rgba(34,197,94,0.15); color: #4ade80; }
  .tag-uncoded { background: rgba(107,114,128,0.15); color: #9ca3af; }
  .cpi-val { font-size: 10px; color: var(--muted); margin-left: auto; font-family: var(--mono); }
  .verdict-dot { width: 5px; height: 5px; border-radius: 50%; flex-shrink: 0; }

  /* ── Main ── */
  main { flex: 1; overflow-y: auto; display: flex; flex-direction: column; }
  main::-webkit-scrollbar { width: 6px; }
  main::-webkit-scrollbar-track { background: transparent; }
  main::-webkit-scrollbar-thumb { background: var(--border2); border-radius: 3px; }

  /* ── Run Panel ── */
  .run-panel {
    padding: 24px 32px;
    border-bottom: 1px solid var(--border);
    background: var(--surface);
    flex-shrink: 0;
  }
  .run-row { display: flex; align-items: center; gap: 12px; flex-wrap: wrap; }
  .selected-script {
    flex: 1; min-width: 180px;
    background: var(--card); border: 1px solid var(--border2);
    border-radius: 10px; padding: 10px 16px;
    font-family: var(--mono); font-size: 13px; color: var(--text);
  }
  .selected-script .label { font-size: 10px; color: var(--muted); margin-bottom: 2px; font-family: var(--font); text-transform: uppercase; letter-spacing: 0.06em; }
  .selected-script .value { font-weight: 500; }
  .run-btn {
    background: var(--accent); color: white;
    border: none; border-radius: 10px;
    padding: 12px 24px; font-size: 14px; font-weight: 600;
    cursor: pointer; transition: all 0.2s;
    font-family: var(--font); white-space: nowrap;
    display: flex; align-items: center; gap: 8px;
  }
  .run-btn:hover { background: var(--accent2); transform: translateY(-1px); box-shadow: 0 4px 16px rgba(124,111,255,0.4); }
  .run-btn:disabled { opacity: 0.5; cursor: not-allowed; transform: none; box-shadow: none; }
  .dry-btn {
    background: transparent; color: var(--muted);
    border: 1px solid var(--border); border-radius: 10px;
    padding: 12px 18px; font-size: 13px; font-weight: 500;
    cursor: pointer; transition: all 0.2s; font-family: var(--font);
  }
  .dry-btn:hover { border-color: var(--accent); color: var(--accent); }
  .dry-btn:disabled { opacity: 0.4; cursor: not-allowed; }

  /* ── Content area ── */
  .content { flex: 1; padding: 28px 32px; }

  /* ── Empty state ── */
  .empty-state {
    display: flex; flex-direction: column; align-items: center; justify-content: center;
    height: 100%; min-height: 400px; gap: 12px; color: var(--muted);
  }
  .empty-icon { font-size: 48px; opacity: 0.4; }
  .empty-title { font-size: 16px; font-weight: 500; color: var(--dim); }
  .empty-sub { font-size: 13px; text-align: center; max-width: 320px; }

  /* ── Progress ── */
  .progress-section { margin-bottom: 24px; }
  .section-title {
    font-size: 11px; font-weight: 600; color: var(--muted);
    text-transform: uppercase; letter-spacing: 0.08em;
    margin-bottom: 14px; display: flex; align-items: center; gap: 8px;
  }
  .section-title::after { content: ''; flex: 1; height: 1px; background: var(--border); }
  .agents-grid { display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 16px; }
  .agent-pill {
    display: flex; align-items: center; gap: 6px;
    padding: 6px 12px; border-radius: 20px;
    border: 1px solid var(--border); background: var(--card);
    font-size: 11px; font-weight: 600; font-family: var(--mono);
    color: var(--dim); transition: all 0.3s;
  }
  .agent-pill.running { border-color: var(--amber); color: var(--amber); animation: pulse 1.5s infinite; }
  .agent-pill.done { border-color: var(--green); color: var(--green); background: rgba(34,197,94,0.08); }
  .agent-pill.error { border-color: var(--red); color: var(--red); }
  .agent-icon { font-size: 10px; }
  @keyframes pulse { 0%, 100% { opacity: 1; } 50% { opacity: 0.5; } }

  .phase-status {
    display: flex; flex-direction: column; gap: 6px;
  }
  .phase-item {
    display: flex; align-items: center; gap: 10px;
    font-size: 12px; color: var(--dim);
    padding: 8px 14px; border-radius: 8px;
    border: 1px solid transparent; transition: all 0.3s;
  }
  .phase-item.active { color: var(--text); border-color: var(--border); background: var(--card); }
  .phase-item.done { color: var(--green); }
  .phase-spinner {
    width: 14px; height: 14px; border-radius: 50%;
    border: 2px solid var(--border); border-top-color: var(--amber);
    animation: spin 0.8s linear infinite; flex-shrink: 0;
  }
  .phase-check { color: var(--green); font-size: 14px; flex-shrink: 0; }
  .phase-dot { width: 8px; height: 8px; border-radius: 50%; background: var(--border); flex-shrink: 0; }
  @keyframes spin { to { transform: rotate(360deg); } }

  /* ── Results ── */
  .results-section { animation: fadeIn 0.4s ease; }
  @keyframes fadeIn { from { opacity: 0; transform: translateY(8px); } to { opacity: 1; transform: translateY(0); } }

  .verdict-banner {
    border-radius: 12px; padding: 20px 24px;
    margin-bottom: 24px; border: 1px solid;
    display: flex; align-items: center; gap: 16px;
  }
  .verdict-banner.REWORK   { background: rgba(239,68,68,0.08);  border-color: rgba(239,68,68,0.3);  }
  .verdict-banner.KILL     { background: rgba(239,68,68,0.12);  border-color: rgba(239,68,68,0.4);  }
  .verdict-banner.SCALE-WATCH { background: rgba(245,158,11,0.08); border-color: rgba(245,158,11,0.3); }
  .verdict-banner.WINNER   { background: rgba(34,197,94,0.08);  border-color: rgba(34,197,94,0.3);  }
  .verdict-banner.INCONCLUSIVE { background: rgba(107,114,128,0.08); border-color: rgba(107,114,128,0.3); }

  .verdict-badge {
    font-size: 13px; font-weight: 700; padding: 6px 14px;
    border-radius: 20px; letter-spacing: 0.05em; text-transform: uppercase; flex-shrink: 0;
  }
  .REWORK .verdict-badge   { background: rgba(239,68,68,0.2);  color: #f87171; }
  .KILL .verdict-badge     { background: rgba(239,68,68,0.25); color: #f87171; }
  .SCALE-WATCH .verdict-badge { background: rgba(245,158,11,0.2); color: #fbbf24; }
  .WINNER .verdict-badge   { background: rgba(34,197,94,0.2);  color: #4ade80; }
  .INCONCLUSIVE .verdict-badge { background: rgba(107,114,128,0.2); color: #9ca3af; }

  .verdict-metrics { display: flex; gap: 20px; flex-wrap: wrap; }
  .metric-item { display: flex; flex-direction: column; gap: 1px; }
  .metric-label { font-size: 9px; color: var(--muted); text-transform: uppercase; letter-spacing: 0.07em; }
  .metric-value { font-size: 15px; font-weight: 600; font-family: var(--mono); }

  /* ── Findings ── */
  .findings-list { display: flex; flex-direction: column; gap: 16px; }
  .finding-card {
    background: var(--card); border: 1px solid var(--border);
    border-radius: 12px; overflow: hidden;
    transition: border-color 0.2s;
  }
  .finding-card:hover { border-color: var(--border2); }
  .finding-header {
    padding: 14px 18px; display: flex; align-items: center;
    gap: 10px; cursor: pointer; user-select: none;
    border-bottom: 1px solid var(--border);
  }
  .finding-num {
    width: 22px; height: 22px; border-radius: 50%;
    background: rgba(124,111,255,0.15); color: var(--accent);
    display: flex; align-items: center; justify-content: center;
    font-size: 11px; font-weight: 700; flex-shrink: 0;
  }
  .finding-title { flex: 1; font-size: 13px; font-weight: 500; }
  .finding-conf {
    font-size: 10px; font-weight: 600; padding: 2px 8px;
    border-radius: 10px; text-transform: uppercase; letter-spacing: 0.05em;
  }
  .conf-HIGH   { background: rgba(34,197,94,0.15);  color: #4ade80; }
  .conf-MEDIUM { background: rgba(245,158,11,0.15); color: #fbbf24; }
  .conf-LOW    { background: rgba(107,114,128,0.15); color: #9ca3af; }
  .finding-chevron { color: var(--dim); font-size: 12px; transition: transform 0.2s; }
  .finding-card.open .finding-chevron { transform: rotate(180deg); }

  .finding-body { padding: 18px; display: none; }
  .finding-card.open .finding-body { display: block; }

  .finding-section { margin-bottom: 16px; }
  .finding-section:last-child { margin-bottom: 0; }
  .fs-label {
    font-size: 10px; font-weight: 700; color: var(--muted);
    text-transform: uppercase; letter-spacing: 0.08em; margin-bottom: 6px;
  }
  .fs-text { font-size: 13px; color: var(--text); line-height: 1.65; }
  .quote-block {
    background: rgba(0,0,0,0.3); border-left: 3px solid var(--accent);
    border-radius: 0 6px 6px 0; padding: 10px 14px; margin: 6px 0;
    font-family: var(--mono); font-size: 12px; color: #c4b5fd;
    line-height: 1.6; white-space: pre-wrap; word-break: break-word;
  }
  .quote-loc { font-size: 10px; color: var(--muted); margin-bottom: 4px; font-family: var(--font); }
  .fix-box {
    background: rgba(34,197,94,0.06); border: 1px solid rgba(34,197,94,0.2);
    border-radius: 8px; padding: 12px 14px;
    font-size: 13px; line-height: 1.65;
  }

  /* ── Raw brief fallback ── */
  .raw-brief {
    background: var(--card); border: 1px solid var(--border);
    border-radius: 12px; padding: 24px;
    font-family: var(--mono); font-size: 12px; line-height: 1.8;
    white-space: pre-wrap; word-break: break-word;
    color: var(--text);
  }

  /* ── Toast ── */
  .toast {
    position: fixed; bottom: 24px; right: 24px;
    background: var(--card); border: 1px solid var(--border);
    border-radius: 10px; padding: 12px 16px;
    font-size: 13px; color: var(--text);
    box-shadow: 0 8px 32px rgba(0,0,0,0.4);
    animation: slideUp 0.3s ease;
    z-index: 999;
  }
  @keyframes slideUp { from { opacity: 0; transform: translateY(16px); } to { opacity: 1; transform: translateY(0); } }
</style>
</head>
<body>

<header>
  <div class="logo">
    <div class="logo-dot"></div>
    <span class="logo-text">TAB Rework Diagnostic <span class="logo-sub">Mode A — Writer Brief</span></span>
  </div>
  <div class="header-right">
    <div class="key-status">
      <div class="key-dot" id="keyDot"></div>
      <span id="keyLabel">Checking key...</span>
    </div>
  </div>
</header>

<div class="app">

  <!-- Sidebar -->
  <aside>
    <!-- Tabs -->
    <div class="tab-row">
      <button class="tab-btn active" onclick="switchTab('corpus', this)">Corpus Scripts</button>
      <button class="tab-btn" onclick="switchTab('new', this)">+ New Script</button>
    </div>

    <!-- Tab: Corpus -->
    <div class="tab-panel active" id="tab-corpus">
      <div class="sidebar-header">
        <input class="search-box" id="searchBox" placeholder="Search code, family, base…" oninput="filterScripts()">
        <div class="filter-row">
          <button class="filter-btn active" onclick="setFilter('all', this)">All</button>
          <button class="filter-btn" onclick="setFilter('coded', this)">Coded</button>
          <button class="filter-btn" onclick="setFilter('fitp', this)">fitp</button>
          <button class="filter-btn" onclick="setFilter('rof', this)">rof</button>
          <button class="filter-btn" onclick="setFilter('extended_rof', this)">ext_rof</button>
        </div>
      </div>
      <div class="script-list" id="scriptList"></div>
    </div>

    <!-- Tab: New Script -->
    <div class="tab-panel" id="tab-new">
      <div class="new-script-form">

        <div>
          <div class="form-label">Base *</div>
          <select class="form-select" id="newBase">
            <option value="">— select base —</option>
            <option value="fitp">fitp</option>
            <option value="rof">rof</option>
            <option value="extended_rof">extended_rof</option>
          </select>
        </div>

        <div>
          <div class="form-label">Q1 Family (optional)</div>
          <input class="form-input" id="newFamily" placeholder="e.g. Cinderluna  (auto-detect if blank)">
        </div>

        <div>
          <div class="form-label">Script Text *</div>
          <textarea class="script-textarea" id="newScriptText"
            placeholder="Paste full script here…"
            oninput="updateCharCount()"></textarea>
          <div class="char-count" id="charCount">0 characters</div>
        </div>

        <div>
          <div class="form-label">Or upload a .txt file</div>
          <input type="file" id="fileInput" accept=".txt,.csv" style="display:none" onchange="loadFile(this)">
          <button class="upload-btn" onclick="document.getElementById('fileInput').click()">
            📂  Choose file…
          </button>
        </div>

        <button class="new-run-btn" id="newRunBtn" onclick="runNewScript()">
          ▶ Run Diagnostic
        </button>

      </div>
    </div>
  </aside>

  <!-- Main -->
  <main>
    <div class="run-panel">
      <div class="run-row">
        <div class="selected-script">
          <div class="label">Selected Script</div>
          <div class="value" id="selectedLabel">— choose from sidebar</div>
        </div>
        <button class="run-btn" id="runBtn" onclick="runDiagnostic(false)" disabled>
          ▶ Run Diagnostic
        </button>
        <button class="dry-btn" id="dryBtn" onclick="runDiagnostic(true)" disabled>
          ⚡ Dry Run
        </button>
      </div>
    </div>

    <div class="content" id="content">
      <div class="empty-state" id="emptyState">
        <div class="empty-icon">🔬</div>
        <div class="empty-title">No script selected</div>
        <div class="empty-sub">Pick a script from the sidebar and click Run Diagnostic to generate a writer-facing brief.</div>
      </div>
    </div>
  </main>

</div>

<script>
const SCRIPTS = {{ scripts|safe }};
let selected = null;
let activeFilter = 'all';
let running = false;

// ── Key check ──────────────────────────────────────────────────────
fetch('/key-check').then(r => r.json()).then(d => {
  document.getElementById('keyDot').style.background = d.ok ? '#22c55e' : '#ef4444';
  document.getElementById('keyLabel').textContent = d.ok ? 'API Key Ready' : 'No API Key';
});

// ── Script list ────────────────────────────────────────────────────
function verdictColor(v) {
  if (!v) return '#4a5168';
  v = v.toUpperCase();
  if (v.includes('WINNER')) return '#22c55e';
  if (v.includes('REWORK')) return '#ef4444';
  if (v.includes('SCALE')) return '#f59e0b';
  if (v.includes('KILL')) return '#ef4444';
  return '#4a5168';
}

function renderScripts() {
  const q = document.getElementById('searchBox').value.toLowerCase();
  const list = document.getElementById('scriptList');
  list.innerHTML = '';
  SCRIPTS.filter(s => {
    if (activeFilter === 'coded' && !s.coded) return false;
    if (activeFilter === 'fitp' && s.base !== 'fitp') return false;
    if (activeFilter === 'rof' && s.base !== 'rof') return false;
    if (activeFilter === 'extended_rof' && s.base !== 'extended_rof') return false;
    if (!q) return true;
    return s.code.toLowerCase().includes(q) || s.family.toLowerCase().includes(q) || s.base.toLowerCase().includes(q);
  }).forEach(s => {
    const el = document.createElement('div');
    el.className = 'script-item' + (selected === s.code ? ' selected' : '');
    el.onclick = () => selectScript(s);
    el.innerHTML = `
      <div style="display:flex;align-items:center;gap:6px;">
        <div class="verdict-dot" style="background:${verdictColor(s.verdict)}"></div>
        <span class="script-code">${s.code}</span>
        ${s.cpi ? `<span class="cpi-val">$${parseFloat(s.cpi).toFixed(2)}</span>` : ''}
      </div>
      <div class="script-meta">
        ${s.base ? `<span class="tag tag-base">${s.base}</span>` : ''}
        ${s.coded ? '<span class="tag tag-coded">coded</span>' : '<span class="tag tag-uncoded">raw</span>'}
        ${s.family ? `<span style="font-size:10px;color:#4a5168;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;max-width:120px;">${s.family}</span>` : ''}
      </div>`;
    list.appendChild(el);
  });
}

function filterScripts() { renderScripts(); }
function setFilter(f, btn) {
  activeFilter = f;
  document.querySelectorAll('.filter-btn').forEach(b => b.classList.remove('active'));
  btn.classList.add('active');
  renderScripts();
}

function selectScript(s) {
  selected = s.code;
  document.getElementById('selectedLabel').textContent = `${s.code}${s.base ? '  ·  ' + s.base : ''}${s.family ? '  ·  ' + s.family : ''}`;
  document.getElementById('runBtn').disabled = false;
  document.getElementById('dryBtn').disabled = false;
  renderScripts();
}

renderScripts();

// ── Agents ────────────────────────────────────────────────────────
const AGENTS = ['L1','L2L3','L4','L5','L6','L7','L9','L10','L11'];
const agentState = {};

function resetAgents() {
  AGENTS.forEach(a => { agentState[a] = 'waiting'; });
}

function agentIcon(state) {
  if (state === 'done')    return '✓';
  if (state === 'running') return '●';
  if (state === 'error')   return '✗';
  return '○';
}

function renderProgress() {
  return `
  <div class="progress-section">
    <div class="section-title">Phase 1 — Lens Agents</div>
    <div class="agents-grid" id="agentsGrid">
      ${AGENTS.map(a => `
        <div class="agent-pill ${agentState[a] === 'done' ? 'done' : agentState[a] === 'running' ? 'running' : agentState[a] === 'error' ? 'error' : ''}" id="pill-${a}">
          <span class="agent-icon">${agentIcon(agentState[a])}</span>${a}
        </div>`).join('')}
    </div>
    <div class="phase-status" id="phaseStatus">
      <div class="phase-item" id="phase2item">
        <div class="phase-dot"></div>Phase 2 — Discriminant Gate + Synthesis
      </div>
      <div class="phase-item" id="phase3item">
        <div class="phase-dot"></div>Phase 3 — Writer Brief
      </div>
    </div>
  </div>
  <div id="resultsArea"></div>`;
}

function updatePill(agent, state) {
  agentState[agent] = state;
  const pill = document.getElementById(`pill-${agent}`);
  if (!pill) return;
  pill.className = `agent-pill ${state}`;
  pill.innerHTML = `<span class="agent-icon">${agentIcon(state)}</span>${agent}`;
}

function setPhaseActive(phaseId) {
  const el = document.getElementById(phaseId);
  if (!el) return;
  el.className = 'phase-item active';
  el.innerHTML = `<div class="phase-spinner"></div>${el.textContent.trim()}`;
}
function setPhaseComplete(phaseId) {
  const el = document.getElementById(phaseId);
  if (!el) return;
  el.className = 'phase-item done';
  el.innerHTML = `<span class="phase-check">✓</span>${el.textContent.replace('✓','').trim()}`;
}

// ── Run ───────────────────────────────────────────────────────────
function runDiagnostic(dry) {
  if (!selected || running) return;
  running = true;
  document.getElementById('runBtn').disabled = true;
  document.getElementById('dryBtn').disabled = true;

  resetAgents();
  document.getElementById('emptyState') && (document.getElementById('emptyState').style.display = 'none');
  document.getElementById('content').innerHTML = renderProgress();

  const url = `/run?code=${encodeURIComponent(selected)}&dry=${dry ? 1 : 0}`;
  const es = new EventSource(url);
  let phase1Done = false;

  es.onmessage = e => {
    const d = JSON.parse(e.data);

    if (d.type === 'progress') {
      const line = d.line;
      // Agent complete: "  ✓ L1" or "  ✗ L1: error"
      const doneMatch = line.match(/✓\s+([A-Z0-9]+)/);
      const errMatch  = line.match(/✗\s+([A-Z0-9]+)/);
      const normAgent = a => a.replace(/L(\d)L(\d)/, 'L$1L$2').toUpperCase();

      if (doneMatch) { updatePill(normAgent(doneMatch[1]), 'done'); }
      if (errMatch)  { updatePill(normAgent(errMatch[1]),  'error'); }

      // Phase transitions
      if (line.includes('Phase 2') && line.includes('gate')) { setPhaseActive('phase2item'); phase1Done = true; }
      if (line.includes('Phase 2') && line.includes('synthesis')) {}
      if (line.includes('Phase 3')) { setPhaseComplete('phase2item'); setPhaseActive('phase3item'); }
    }

    if (d.type === 'brief') {
      setPhaseComplete('phase2item');
      setPhaseComplete('phase3item');
      renderBrief(d.content);
    }

    if (d.type === 'error') {
      document.getElementById('resultsArea').innerHTML =
        `<div style="color:#f87171;background:rgba(239,68,68,0.1);border:1px solid rgba(239,68,68,0.3);border-radius:10px;padding:16px;font-size:13px;">
          <strong>Error:</strong> ${d.msg}
        </div>`;
      finish(es);
    }

    if (d.type === 'done') { finish(es); }
  };

  es.onerror = () => { finish(es); };
}

function finish(es) {
  es.close();
  running = false;
  document.getElementById('runBtn').disabled = false;
  document.getElementById('dryBtn').disabled = false;
}

// ── Brief renderer ────────────────────────────────────────────────
function parseBrief(text) {
  // Extract verdict line
  const verdictMatch = text.match(/VERDICT:\s*([^\n]+)/);
  const verdict = verdictMatch ? verdictMatch[1].trim() : '';
  const verdictKey = verdict.split(' ')[0].replace(/[^A-Z\-]/g,'');

  // Extract metrics
  const cpiMatch     = text.match(/CPI:\s*\$?([\d.]+)/);
  const spendMatch   = text.match(/Spend:\s*\$?([\d.]+)/);
  const installMatch = text.match(/Installs:\s*([\d.]+)/);

  // Extract findings
  const findings = [];
  const findRe = /━━━ FINDING (\d+) ━━━([\s\S]*?)(?=━━━ FINDING \d+|━━━ (?:SCALE-WATCH|KILL)|$)/g;
  let m;
  while ((m = findRe.exec(text)) !== null) {
    const body = m[2].trim();
    const get = label => {
      const rx = new RegExp(`${label}[:\\s]+([\\s\\S]*?)(?=WHAT'S WRONG:|WHERE IN YOUR SCRIPT:|WHY IT FAILS:|FIX:|Fix confidence:|━━━|$)`);
      const match = body.match(rx);
      return match ? match[1].trim() : '';
    };
    const whatWrong  = get("WHAT'S WRONG");
    const whereInScript = get("WHERE IN YOUR SCRIPT");
    const whyFails   = get("WHY IT FAILS");
    const fix        = get("FIX");
    const confMatch  = body.match(/Fix confidence:\s*(HIGH|MEDIUM|LOW)/i);
    const conf = confMatch ? confMatch[1].toUpperCase() : '';

    // Extract first line of WHAT'S WRONG as title
    const title = whatWrong.split('\n')[0].trim().slice(0, 80) + (whatWrong.length > 80 ? '…' : '');

    findings.push({ num: m[1], title, whatWrong, whereInScript, whyFails, fix, conf, body });
  }

  // Scale-watch block
  const scaleMatch = text.match(/━━━ SCALE-WATCH NOTE ━━━([\s\S]*?)(?=━━━|$)/);
  const scaleNote = scaleMatch ? scaleMatch[1].trim() : '';

  // Kill block
  const killMatch = text.match(/━━━ KILL ━━━([\s\S]*?)(?=━━━|$)/);
  const killNote = killMatch ? killMatch[1].trim() : '';

  return { verdict, verdictKey, cpi: cpiMatch?.[1], spend: spendMatch?.[1], installs: installMatch?.[1], findings, scaleNote, killNote, raw: text };
}

function formatWhere(whereText) {
  if (!whereText) return '';
  // Split on ┌─ markers
  const parts = whereText.split(/┌─/).filter(Boolean);
  if (!parts.length) return `<div class="fs-text">${esc(whereText)}</div>`;
  return parts.map(p => {
    const lines = p.split('\n');
    const loc = lines[0].replace(/:$/, '').trim();
    const quote = lines.filter(l => l.includes('│')).map(l => l.replace(/│\s*"?/,'').replace(/"$/,'')).join('\n').trim();
    return `<div class="quote-loc">${esc(loc)}</div><div class="quote-block">${esc(quote)}</div>`;
  }).join('');
}

function esc(s) {
  return String(s || '').replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;');
}

function renderBrief(text) {
  const { verdict, verdictKey, cpi, spend, installs, findings, scaleNote, killNote, raw } = parseBrief(text);

  let html = `<div class="results-section">`;

  // Verdict banner
  html += `<div class="verdict-banner ${verdictKey}">
    <div class="verdict-badge">${esc(verdict)}</div>
    <div class="verdict-metrics">
      ${cpi     ? `<div class="metric-item"><div class="metric-label">CPI</div><div class="metric-value">$${cpi}</div></div>` : ''}
      ${spend   ? `<div class="metric-item"><div class="metric-label">Spend</div><div class="metric-value">$${spend}</div></div>` : ''}
      ${installs? `<div class="metric-item"><div class="metric-label">Installs</div><div class="metric-value">${installs}</div></div>` : ''}
    </div>
  </div>`;

  // Kill note
  if (killNote) {
    html += `<div style="background:rgba(239,68,68,0.08);border:1px solid rgba(239,68,68,0.3);border-radius:10px;padding:18px;margin-bottom:20px;font-size:13px;line-height:1.7;">
      ${esc(killNote).replace(/\n/g,'<br>')}
    </div>`;
  }

  // Findings
  if (findings.length) {
    html += `<div class="section-title">Findings</div><div class="findings-list">`;
    findings.forEach((f, i) => {
      html += `
      <div class="finding-card ${i === 0 ? 'open' : ''}" id="fc-${i}">
        <div class="finding-header" onclick="toggleFinding(${i})">
          <div class="finding-num">${f.num}</div>
          <div class="finding-title">${esc(f.title)}</div>
          ${f.conf ? `<div class="finding-conf conf-${f.conf}">${f.conf}</div>` : ''}
          <span class="finding-chevron">▼</span>
        </div>
        <div class="finding-body">
          ${f.whatWrong ? `<div class="finding-section"><div class="fs-label">What's Wrong</div><div class="fs-text">${esc(f.whatWrong)}</div></div>` : ''}
          ${f.whereInScript ? `<div class="finding-section"><div class="fs-label">Where In Your Script</div>${formatWhere(f.whereInScript)}</div>` : ''}
          ${f.whyFails ? `<div class="finding-section"><div class="fs-label">Why It Fails</div><div class="fs-text">${esc(f.whyFails)}</div></div>` : ''}
          ${f.fix ? `<div class="finding-section"><div class="fs-label">Fix</div><div class="fix-box">${esc(f.fix)}</div></div>` : ''}
        </div>
      </div>`;
    });
    html += `</div>`;
  }

  // Scale-watch note
  if (scaleNote) {
    html += `<div style="margin-top:20px;background:rgba(245,158,11,0.08);border:1px solid rgba(245,158,11,0.25);border-radius:10px;padding:18px;">
      <div class="section-title" style="margin-bottom:10px;">Scale-Watch Note</div>
      <div style="font-size:13px;line-height:1.7;">${esc(scaleNote).replace(/\n/g,'<br>')}</div>
    </div>`;
  }

  // If parsing failed to extract findings, show raw brief
  if (!findings.length && !killNote) {
    html += `<div class="section-title">Brief</div><div class="raw-brief">${esc(raw)}</div>`;
  }

  html += `</div>`;
  document.getElementById('resultsArea').innerHTML = html;
}

function toggleFinding(i) {
  document.getElementById(`fc-${i}`).classList.toggle('open');
}

// ── Tabs ──────────────────────────────────────────────────────────
function switchTab(name, btn) {
  document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
  document.querySelectorAll('.tab-panel').forEach(p => p.classList.remove('active'));
  btn.classList.add('active');
  document.getElementById('tab-' + name).classList.add('active');
}

// ── New Script ────────────────────────────────────────────────────
function updateCharCount() {
  const len = document.getElementById('newScriptText').value.length;
  document.getElementById('charCount').textContent = len.toLocaleString() + ' characters';
}

function loadFile(input) {
  const file = input.files[0];
  if (!file) return;
  const reader = new FileReader();
  reader.onload = e => {
    document.getElementById('newScriptText').value = e.target.result;
    updateCharCount();
  };
  reader.readAsText(file);
}

function runNewScript() {
  const base   = document.getElementById('newBase').value.trim();
  const family = document.getElementById('newFamily').value.trim();
  const text   = document.getElementById('newScriptText').value.trim();

  if (!base)  { alert('Please select a base (fitp / rof / extended_rof).'); return; }
  if (!text)  { alert('Please paste or upload a script.'); return; }
  if (running) return;

  running = true;
  document.getElementById('newRunBtn').disabled = true;
  document.getElementById('emptyState') && (document.getElementById('emptyState').style.display = 'none');

  resetAgents();
  document.getElementById('content').innerHTML = renderProgress();

  // POST the script text to the backend
  fetch('/run-new', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ text, base, family })
  }).then(r => r.json()).then(d => {
    if (d.error) {
      document.getElementById('resultsArea').innerHTML =
        `<div style="color:#f87171;background:rgba(239,68,68,0.1);border:1px solid rgba(239,68,68,0.3);border-radius:10px;padding:16px;font-size:13px;"><strong>Error:</strong> ${d.error}</div>`;
      running = false;
      document.getElementById('newRunBtn').disabled = false;
      return;
    }
    // Stream progress via SSE using the job_id
    const es = new EventSource('/stream/' + d.job_id);
    es.onmessage = e => {
      const msg = JSON.parse(e.data);
      if (msg.type === 'progress') {
        const doneMatch = msg.line.match(/✓\s+([A-Z0-9]+)/);
        const errMatch  = msg.line.match(/✗\s+([A-Z0-9]+)/);
        const norm = a => a.replace(/L(\d)L(\d)/, 'L$1L$2').toUpperCase();
        if (doneMatch) updatePill(norm(doneMatch[1]), 'done');
        if (errMatch)  updatePill(norm(errMatch[1]),  'error');
        if (msg.line.includes('Phase 2') && msg.line.includes('gate'))    setPhaseActive('phase2item');
        if (msg.line.includes('Phase 3'))  { setPhaseComplete('phase2item'); setPhaseActive('phase3item'); }
      }
      if (msg.type === 'brief') { setPhaseComplete('phase2item'); setPhaseComplete('phase3item'); renderBrief(msg.content); }
      if (msg.type === 'error') {
        document.getElementById('resultsArea').innerHTML =
          `<div style="color:#f87171;background:rgba(239,68,68,0.1);border:1px solid rgba(239,68,68,0.3);border-radius:10px;padding:16px;font-size:13px;"><strong>Error:</strong> ${msg.msg}</div>`;
        finish(es);
      }
      if (msg.type === 'done') finish(es);
    };
    es.onerror = () => finish(es);

    function finish(es) {
      es.close(); running = false;
      document.getElementById('newRunBtn').disabled = false;
    }
  });
}
</script>
</body>
</html>"""


@app.route("/")
def index():
    scripts = load_scripts()
    return render_template_string(HTML, scripts=json.dumps(scripts))


@app.route("/key-check")
def key_check():
    ok = bool(os.environ.get("MADEYE_API_KEY"))
    return {"ok": ok}


@app.route("/run")
def run_stream():
    code = request.args.get("code", "").strip()
    dry  = request.args.get("dry", "0") == "1"

    if not code:
        def err():
            yield f"data: {json.dumps({'type':'error','msg':'No script code provided'})}\n\n"
        return Response(err(), mimetype="text/event-stream")

    def generate():
        tmp = tempfile.mktemp(suffix=".txt")
        cmd = [sys.executable, str(ROOT / "diagnostic" / "tools" / "rework_diagnostic.py"),
               "--script_code", code, "--output", tmp]
        if dry:
            cmd.append("--dry_run")

        env = {**os.environ}
        try:
            proc = subprocess.Popen(cmd, stderr=subprocess.PIPE, text=True,
                                    env=env, cwd=str(ROOT))
            for line in proc.stderr:
                line = line.strip()
                if line:
                    yield f"data: {json.dumps({'type':'progress','line':line})}\n\n"
            proc.wait()

            brief_path = Path(tmp)
            if brief_path.exists():
                brief = brief_path.read_text(encoding="utf-8")
                brief_path.unlink(missing_ok=True)
                yield f"data: {json.dumps({'type':'brief','content':brief})}\n\n"
            else:
                yield f"data: {json.dumps({'type':'error','msg':'Tool produced no output. Check terminal for errors.'})}\n\n"

        except Exception as e:
            yield f"data: {json.dumps({'type':'error','msg':str(e)})}\n\n"

        yield f"data: {json.dumps({'type':'done'})}\n\n"

    return Response(generate(), mimetype="text/event-stream",
                    headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"})


@app.route("/run-new", methods=["POST"])
def run_new_prepare():
    data   = request.get_json(force=True, silent=True) or {}
    text   = (data.get("text") or "").strip()
    base   = (data.get("base") or "").strip()
    family = (data.get("family") or "").strip()

    if not text:
        return {"error": "No script text provided."}, 400
    if not base:
        return {"error": "No base selected."}, 400

    # Write script text to a temp file
    script_fd, script_tmp = tempfile.mkstemp(suffix=".txt")
    os.close(script_fd)
    Path(script_tmp).write_text(text, encoding="utf-8")

    # Reserve an output temp file
    out_fd, output_tmp = tempfile.mkstemp(suffix=".txt")
    os.close(out_fd)

    job_id = str(uuid.uuid4())
    _JOBS[job_id] = {"script_tmp": script_tmp, "output_tmp": output_tmp,
                     "base": base, "family": family}
    return {"job_id": job_id}


@app.route("/stream/<job_id>")
def stream_job(job_id):
    job = _JOBS.pop(job_id, None)
    if not job:
        def _err():
            yield f"data: {json.dumps({'type':'error','msg':'Job not found or already consumed'})}\n\n"
            yield f"data: {json.dumps({'type':'done'})}\n\n"
        return Response(_err(), mimetype="text/event-stream")

    def generate(job):
        script_tmp = job["script_tmp"]
        output_tmp = job["output_tmp"]
        base       = job["base"]
        family     = job["family"]
        try:
            cmd = [sys.executable, str(ROOT / "diagnostic" / "tools" / "rework_diagnostic.py"),
                   "--script_file", script_tmp,
                   "--base_id", base,
                   "--output", output_tmp]
            if family:
                cmd += ["--q1_family", family]

            env = {**os.environ}
            proc = subprocess.Popen(cmd, stderr=subprocess.PIPE, text=True,
                                    env=env, cwd=str(ROOT))
            for line in proc.stderr:
                line = line.strip()
                if line:
                    yield f"data: {json.dumps({'type':'progress','line':line})}\n\n"
            proc.wait()

            brief_path = Path(output_tmp)
            if brief_path.exists() and brief_path.stat().st_size > 0:
                brief = brief_path.read_text(encoding="utf-8")
                brief_path.unlink(missing_ok=True)
                yield f"data: {json.dumps({'type':'brief','content':brief})}\n\n"
            else:
                yield f"data: {json.dumps({'type':'error','msg':'Tool produced no output. Check terminal for errors.'})}\n\n"

        except Exception as e:
            yield f"data: {json.dumps({'type':'error','msg':str(e)})}\n\n"
        finally:
            Path(script_tmp).unlink(missing_ok=True)

        yield f"data: {json.dumps({'type':'done'})}\n\n"

    return Response(generate(job), mimetype="text/event-stream",
                    headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"})


if __name__ == "__main__":
    print("\n  TAB Rework Diagnostic — Web Interface")
    print("  ─────────────────────────────────────")
    print("  Open in browser: http://localhost:8080\n")
    app.run(debug=False, port=8080, threaded=True)

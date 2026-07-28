// ─────────────────────────────────────────────────────────────────────────────
// ADD THIS TO YOUR EXISTING Apps Script (Extensions > Apps Script)
//
// 1. Paste everything below into your existing script file (after the existing code).
// 2. In your existing doPost(e) function, ADD these cases inside the main if/else:
//
//      if (data.action === 'create_inventory') {
//        return handleCreateInventory(data);
//      }
//      if (data.action === 'recolor_inventory') {
//        return handleRecolorInventory();
//      }
//
// 3. Click "Deploy" > "Manage deployments" > update the existing deployment.
//    (Do NOT create a new deployment — it will generate a new URL.)
// ─────────────────────────────────────────────────────────────────────────────

var INVENTORY_TAB_NAME = 'Beat Eval Inventory';

var INVENTORY_HEADERS = [
  'Script Code', 'Script Name', 'Length',
  'Beat Eval Status', 'PS Status', 'Base', 'Q1%',
  'CPI ($)', 'Spend ($)', 'Drive Link'
];

// Color coding — Beat Eval Status
var COLOR_WINNER      = '#d9ead3';  // light green  — Done Winner
var COLOR_LOSER       = '#f4cccc';  // light red    — Done Loser
var COLOR_PENDING     = '#fff2cc';  // light yellow — Pending
var COLOR_SKIP_SHORT  = '#b7b7b7';  // mid gray     — SKIP (Short)
var COLOR_SKIP_OTHER  = '#efefef';  // light gray   — SKIP (Other IP)
var COLOR_DONE        = '#d9ead3';  // alias kept for backwards compat
var COLOR_SKIP        = '#efefef';  // alias kept for backwards compat
var COLOR_HEADER      = '#4a86e8';  // blue header row
var COLOR_HEADER_TEXT = '#ffffff';

// Color coding — PS Status
var COLOR_PS_DONE     = '#b6d7a8';  // deeper green — PS extracted
var COLOR_PS_BASE     = '#cfe2f3';  // light blue   — Base, no PS
var COLOR_PS_PENDING  = '#fff2cc';  // yellow       — Pending extraction
var COLOR_PS_NA       = '#efefef';  // light gray   — N/A

function getPSRowColor(psStatus) {
  if (!psStatus) return COLOR_PS_NA;
  if (psStatus === 'Done — PS extracted') return COLOR_PS_DONE;
  if (psStatus === 'Base — no PS')        return COLOR_PS_BASE;
  if (psStatus === 'Pending')             return COLOR_PS_PENDING;
  return COLOR_PS_NA;  // N/A — Skip, N/A — Beat table pending
}

function getRowColor(status) {
  if (!status) return COLOR_PENDING;
  if (status.indexOf('Done') === 0) {
    if (status.indexOf('Loser') !== -1) return COLOR_LOSER;
    return COLOR_WINNER;  // Winner Pass or Pair N Winner
  }
  if (status === 'Pending') return COLOR_PENDING;
  if (status === 'SKIP (Short)') return COLOR_SKIP_SHORT;
  return COLOR_SKIP_OTHER;  // SKIP (Other IP) or any other SKIP variant
}

function handleCreateInventory(data) {
  var ss = SpreadsheetApp.getActiveSpreadsheet();

  // ── Init phase: create (or clear) the tab + write header ─────────────────
  if (data.phase === 'init') {
    var sheet = ss.getSheetByName(INVENTORY_TAB_NAME);
    if (sheet) {
      sheet.clearContents();
      sheet.clearFormats();
    } else {
      sheet = ss.insertSheet(INVENTORY_TAB_NAME);
    }

    // Header row
    var headerRange = sheet.getRange(1, 1, 1, INVENTORY_HEADERS.length);
    headerRange.setValues([INVENTORY_HEADERS]);
    headerRange.setFontWeight('bold');
    headerRange.setFontColor(COLOR_HEADER_TEXT);
    headerRange.setBackground(COLOR_HEADER);
    headerRange.setHorizontalAlignment('center');

    // Freeze header + set column widths
    sheet.setFrozenRows(1);
    sheet.setColumnWidth(1, 110);   // Script Code
    sheet.setColumnWidth(2, 260);   // Script Name
    sheet.setColumnWidth(3, 65);    // Length
    sheet.setColumnWidth(4, 200);   // Beat Eval Status
    sheet.setColumnWidth(5, 160);   // PS Status
    sheet.setColumnWidth(6, 75);    // Base
    sheet.setColumnWidth(7, 55);    // Q1%
    sheet.setColumnWidth(8, 70);    // CPI
    sheet.setColumnWidth(9, 75);    // Spend
    sheet.setColumnWidth(10, 320);  // Drive Link

    return ContentService
      .createTextOutput(JSON.stringify({ success: true, message: 'Tab initialized' }))
      .setMimeType(ContentService.MimeType.JSON);
  }

  // ── Append phase: write rows ───────────────────────────────────────────────
  if (data.phase === 'append') {
    var sheet = ss.getSheetByName(INVENTORY_TAB_NAME);
    if (!sheet) {
      return ContentService
        .createTextOutput(JSON.stringify({ success: false, error: 'Tab not found — run init first' }))
        .setMimeType(ContentService.MimeType.JSON);
    }

    var rows = data.rows || [];
    if (rows.length === 0) {
      return ContentService
        .createTextOutput(JSON.stringify({ success: true, rows_written: 0 }))
        .setMimeType(ContentService.MimeType.JSON);
    }

    var lastRow = sheet.getLastRow();
    var startRow = lastRow + 1;

    var values = rows.map(function(r) {
      return [
        r.code      || '',
        r.name      || '',
        r.length    || '',
        r.status    || '',
        r.ps_status || '',
        r.base      || '',
        r.q1_pct !== undefined && r.q1_pct !== null ? r.q1_pct : '',
        r.cpi    !== undefined && r.cpi    !== null ? r.cpi    : '',
        r.spend  !== undefined && r.spend  !== null ? r.spend  : '',
        r.link   || '',
      ];
    });

    var range = sheet.getRange(startRow, 1, values.length, INVENTORY_HEADERS.length);
    range.setValues(values);

    // Color coding — Beat Eval Status (whole row) + PS Status (column 5 only)
    for (var i = 0; i < rows.length; i++) {
      var rowNum = startRow + i;
      sheet.getRange(rowNum, 1, 1, INVENTORY_HEADERS.length).setBackground(getRowColor(rows[i].status));
      sheet.getRange(rowNum, 5, 1, 1).setBackground(getPSRowColor(rows[i].ps_status));
    }

    return ContentService
      .createTextOutput(JSON.stringify({ success: true, rows_written: rows.length }))
      .setMimeType(ContentService.MimeType.JSON);
  }

  return ContentService
    .createTextOutput(JSON.stringify({ success: false, error: 'Unknown phase: ' + data.phase }))
    .setMimeType(ContentService.MimeType.JSON);
}

// ── Recolor all existing rows in the inventory tab ────────────────────────────
// Call via: { "action": "recolor_inventory" }
// Reads column D (Beat Eval Status) for every data row and applies the 5-bucket
// color scheme: Winner (green), Loser (red), Pending (yellow),
// SKIP Short (mid gray), SKIP Other IP (light gray).
function handleRecolorInventory() {
  var ss = SpreadsheetApp.getActiveSpreadsheet();
  var sheet = ss.getSheetByName(INVENTORY_TAB_NAME);
  if (!sheet) {
    return ContentService
      .createTextOutput(JSON.stringify({ success: false, error: 'Tab not found' }))
      .setMimeType(ContentService.MimeType.JSON);
  }

  var lastRow = sheet.getLastRow();
  if (lastRow < 2) {
    return ContentService
      .createTextOutput(JSON.stringify({ success: true, rows_colored: 0 }))
      .setMimeType(ContentService.MimeType.JSON);
  }

  // Read all status values from column D in one batch call
  var statusCol = sheet.getRange(2, 4, lastRow - 1, 1).getValues();
  var numCols = INVENTORY_HEADERS.length;

  for (var i = 0; i < statusCol.length; i++) {
    var status = statusCol[i][0] || '';
    var rowNum = i + 2;
    sheet.getRange(rowNum, 1, 1, numCols).setBackground(getRowColor(status));
  }

  return ContentService
    .createTextOutput(JSON.stringify({ success: true, rows_colored: statusCol.length }))
    .setMimeType(ContentService.MimeType.JSON);
}

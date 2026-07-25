// ─────────────────────────────────────────────────────────────────────────────
// ADD THIS TO YOUR EXISTING Apps Script (Extensions > Apps Script)
//
// 1. Paste everything below into your existing script file (after the existing code).
// 2. In your existing doPost(e) function, ADD this case inside the main if/else:
//
//      if (data.action === 'create_inventory') {
//        return handleCreateInventory(data);
//      }
//
// 3. Click "Deploy" > "Manage deployments" > update the existing deployment.
//    (Do NOT create a new deployment — it will generate a new URL.)
// ─────────────────────────────────────────────────────────────────────────────

var INVENTORY_TAB_NAME = 'Beat Eval Inventory';

var INVENTORY_HEADERS = [
  'Script Code', 'Script Name', 'Length',
  'Beat Eval Status', 'Base', 'Q1%',
  'CPI ($)', 'Spend ($)', 'Drive Link'
];

// Color coding
var COLOR_DONE    = '#d9ead3';  // light green
var COLOR_PENDING = '#fff2cc';  // light yellow
var COLOR_SKIP    = '#f3f3f3';  // light gray
var COLOR_HEADER  = '#4a86e8';  // blue header row
var COLOR_HEADER_TEXT = '#ffffff';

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
    sheet.setColumnWidth(5, 75);    // Base
    sheet.setColumnWidth(6, 55);    // Q1%
    sheet.setColumnWidth(7, 70);    // CPI
    sheet.setColumnWidth(8, 75);    // Spend
    sheet.setColumnWidth(9, 320);   // Drive Link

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
        r.code   || '',
        r.name   || '',
        r.length || '',
        r.status || '',
        r.base   || '',
        r.q1_pct !== undefined && r.q1_pct !== null ? r.q1_pct : '',
        r.cpi    !== undefined && r.cpi    !== null ? r.cpi    : '',
        r.spend  !== undefined && r.spend  !== null ? r.spend  : '',
        r.link   || '',
      ];
    });

    var range = sheet.getRange(startRow, 1, values.length, INVENTORY_HEADERS.length);
    range.setValues(values);

    // Color coding by status
    for (var i = 0; i < rows.length; i++) {
      var rowNum = startRow + i;
      var status = rows[i].status || '';
      var color;
      if (status.indexOf('Done') === 0) {
        color = COLOR_DONE;
      } else if (status === 'Pending') {
        color = COLOR_PENDING;
      } else {
        color = COLOR_SKIP;
      }
      sheet.getRange(rowNum, 1, 1, INVENTORY_HEADERS.length).setBackground(color);
    }

    return ContentService
      .createTextOutput(JSON.stringify({ success: true, rows_written: rows.length }))
      .setMimeType(ContentService.MimeType.JSON);
  }

  return ContentService
    .createTextOutput(JSON.stringify({ success: false, error: 'Unknown phase: ' + data.phase }))
    .setMimeType(ContentService.MimeType.JSON);
}

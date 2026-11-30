// Google Sheets · GS3 · Apps Script: automatizar Sheets con JavaScript
//
// EXPLICADO FÁCIL:
// Apps Script es como VBA para Google: escribes pequeñas funciones en JavaScript que
// hacen tareas por ti, incluso de noche.
//
// FÓRMULAS / SINTAXIS:
//   SpreadsheetApp
//   getRange
//   getValues
//   triggers
//   UrlFetchApp
//   MailApp

function resaltarBajos() {
  const hoja = SpreadsheetApp.getActiveSheet();
  const datos = hoja.getRange('B2:B100').getValues();
  datos.forEach((fila, i) => {
    if (fila[0] < 100) hoja.getRange(i + 2, 2).setBackground('red');
  });
}
→ Se ejecuta a mano o con un disparador diario.

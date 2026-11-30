' Excel · XL3 · Macros, VBA y Office Scripts
'
' EXPLICADO FÁCIL:
' Si haces la misma tarea todos los días, grábala una vez y que Excel la repita por
' ti.
'
' FÓRMULAS / SINTAXIS:
'   Alt+F11
'   Sub
'   Range("A1")
'   .xlsm
'   Office Scripts
'   ScreenUpdating

Ejemplo VBA (conceptual):
Sub ResaltarBajos()
    Dim c As Range
    For Each c In Range("B2:B100")
        If c.Value < 100 Then c.Interior.Color = vbRed
    Next c
End Sub
→ Recorre B2:B100 y pinta de rojo las celdas menores a 100.

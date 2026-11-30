# Machine Learning · ML1 · Métricas de clasificación
#
# EXPLICADO FÁCIL:
# Un detector de fraude que dice 'no hay fraude' siempre acierta el 99,9 % si solo el
# 0,1 % es fraude… y no sirve de nada. La exactitud engaña con clases desbalanceadas.
#
# FÓRMULAS / SINTAXIS:
#   Precisión = VP/(VP+FP)
#   Recall = VP/(VP+FN)
#   F1 = 2PR/(P+R)
#   ROC-AUC
#   PR-AUC

from sklearn.metrics import confusion_matrix, precision_score, recall_score, f1_score
y = [1,0,0,1,1,0,0,0,1,0]
p = [1,0,1,1,0,0,0,0,1,0]
print(confusion_matrix(y,p))
print("precisión", precision_score(y,p), "recall", recall_score(y,p), "F1", round(f1_score(y,p),3))

# --- RESULTADO ESPERADO ---
# [[5 1]
#  [1 3]]
# precisión 0.75 recall 0.75 F1 0.75

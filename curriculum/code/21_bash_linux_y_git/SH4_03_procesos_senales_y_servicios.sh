# Bash, Linux y Git · SH4 · Procesos, señales y servicios
#
# EXPLICADO FÁCIL:
# Un proceso es un programa en marcha. Puedes verlo, pausarlo, avisarle que termine y,
# si no obedece, forzarlo. systemd es el jefe que arranca los servicios del sistema.
#
# FÓRMULAS / SINTAXIS:
#   ps
#   top
#   kill -TERM
#   nohup
#   systemctl
#   journalctl
#   cron
#   lsof
#   ss

sleep 30 &
pid=$!
echo "lanzado en segundo plano"
kill -TERM "$pid"
wait "$pid" 2>/dev/null || true
if kill -0 "$pid" 2>/dev/null; then echo "sigue vivo"; else echo "proceso terminado"; fi

# --- RESULTADO ESPERADO ---
# lanzado en segundo plano
# proceso terminado

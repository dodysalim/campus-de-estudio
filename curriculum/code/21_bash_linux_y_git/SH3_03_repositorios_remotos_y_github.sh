# Bash, Linux y Git · SH3 · Repositorios remotos y GitHub
#
# EXPLICADO FÁCIL:
# GitHub es como una nube para tus repositorios: guardas allí una copia, la comparten
# otros y todos pueden proponer cambios. Es el portafolio de los programadores.
#
# FÓRMULAS / SINTAXIS:
#   git clone url
#   git remote add origin url
#   git push
#   git pull
#   pull request
#   .gitignore

git init -q
echo "datos/\n*.log\n.env" > .gitignore
cat .gitignore
git add .gitignore && git commit -q -m "Agrega .gitignore"
git remote add origin https://github.com/usuario/proyecto.git
git remote -v

# --- RESULTADO ESPERADO ---
# datos/\n*.log\n.env
# origin	https://github.com/usuario/proyecto.git (fetch)
# origin	https://github.com/usuario/proyecto.git (push)

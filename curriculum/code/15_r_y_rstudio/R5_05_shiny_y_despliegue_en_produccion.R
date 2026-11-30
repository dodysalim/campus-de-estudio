# R y RStudio · R5 · Shiny y despliegue en producción
#
# EXPLICADO FÁCIL:
# Shiny convierte tu análisis en una página web interactiva: el usuario mueve un
# control y el gráfico cambia al instante, sin saber programar.
#
# FÓRMULAS / SINTAXIS:
#   ui / server
#   reactive
#   observeEvent
#   módulos
#   golem / rhino
#   plumber
#   Docker
#   Posit Connect

library(shiny)
ui <- fluidPage(
  sliderInput("n", "Observaciones", 10, 1000, 200),
  plotOutput("hist")
)
server <- function(input, output) {
  output$hist <- renderPlot(hist(rnorm(input$n), main = "Normal"))
}
shinyApp(ui, server)

# --- RESULTADO ESPERADO ---
# (se abre una página con un deslizador; al moverlo, el histograma se redibuja)

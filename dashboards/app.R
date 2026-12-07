library(shiny)
ui <- fluidPage(titlePanel("MMM Lab — simulador sintético"),sidebarLayout(sidebarPanel(sliderInput("search","Search",0,50000,18000,step=1000),sliderInput("social","Social",0,50000,15000,step=1000),sliderInput("tv","TV",0,50000,22000,step=1000)),mainPanel(verbatimTextOutput("metrics"),plotOutput("contrib"),plotOutput("curves"))))
server <- function(input,output,session){
 a <- c(.25,.5,.7); h <- c(18000,15000,22000); b <- c(45000,38000,55000); k <- h*(1-a)
 x <- reactive(c(input$search,input$social,input$tv))
 y <- reactive(b*x()/(k+x()))
 output$metrics <- renderPrint(c(spend=sum(x()),incremental_revenue=sum(y()),iROAS=if(sum(x())>0) sum(y())/sum(x()) else NA))
 output$contrib <- renderPlot(barplot(y(),names.arg=c("Search","Social","TV"),ylab="Incremental revenue"))
 output$curves <- renderPlot({g<-seq(0,50000,1000);matplot(g,sapply(1:3,function(i)b[i]*g/(k[i]+g)),type="l",lty=1,xlab="Spend",ylab="Incremental revenue");legend("bottomright",c("Search","Social","TV"),col=1:3,lty=1)})
}
shinyApp(ui,server)

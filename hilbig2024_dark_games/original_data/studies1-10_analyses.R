
library(ggplot2)
library(psych)
library(car)
library(stringr)
library(gridExtra)



#working directory
setwd("D:/Eigene Dateien/Psychologie/Publications/_Papers/in prep - D games sd4/data&code")

#data sets 
names <- c('dg', 'dg2', 'ug1', 'ug', 'urg', 'urg2', 'fg', 'pdg', 'cg', 'shg')
fullnames <- c('Dictator', 'Dictator (binary)',  'Ultimatum (Proposer)', 'Ultimatum (Responder)', 'Uncostly Retaliation', 'Uncostly Retaliation (binary)', 'Faith Game', 'Prisoner`s Dilemma', 'Chicken', 'Stag Hunt')


#prepare figures 
Dplots <- as.list( NULL )
Incplots <- as.list( NULL )


#loop through studies
for(k in 1:length(names)){
  
  # read data
  game <- names[k]
  gamename <- fullnames[k]
  print(game)
  
  file <- paste0(game, '.csv')
  data <- read.csv2(file)
  
  # standardize all traits
  data$M <- scale(data$SD4_mach)
  data$N <- scale(data$SD4_narc)
  data$P <- scale(data$SD4_pathy)
  data$S <- scale(data$SD4_sad)
  data$D <- scale(data$d)
   
  # CI level
  CIlev <- .95
  
  # Hypothesis: D is negatively associated with pro-social choice
  
  mod <- glm(GAME ~ D, family="binomial", data = data)
  summary(mod)
  round(exp(coefficients(mod)),2)
  round(exp(confint(mod, level=CIlev)),2)
  
  OR.D <- round(exp(coefficients(mod)['D']),2)
  OR.D.l <- round(exp(confint(mod, level=CIlev))['D',1],2)
  OR.D.u <- round(exp(confint(mod, level=CIlev))['D',2],2)
  
  # label for figure 
  ll <- paste0('OR = ', OR.D, ' [95%CI: ', OR.D.l, '; ', OR.D.u, ']' )
  
  # save results to file for supplement
  sink("D zero order.txt", append=TRUE) 
  print(paste0(game, "; ", OR.D, "; ", OR.D.l,"; ", OR.D.u ))
  sink()
  
  #create figure
  gp <- ggplot(data, aes(x = D, y = GAME)) + 
    stat_smooth(fullrange = TRUE, color="#008fd5", formula = "y ~ x", method = "glm", method.args = list(family="binomial"), se = T) +
    ggtitle(gamename)+
    ylab("p(prosocial)") +
    xlab("D (standardized)") +
    geom_label(x=0, y=.2, label=ll, color="#008fd5") +
    ylim (c(min(data$GAME), max(data$GAME)))+
    xlim (c(-3, 3))+
    theme_minimal() +
    theme(
      plot.title = element_text(hjust = 0.5, size=13),
      plot.background = element_blank(),
      panel.grid.major = element_line(color='#dddddd'),
      panel.grid.minor = element_blank(),
      panel.border = element_blank(),
      axis.text=element_text(size=9, color='#999999'),
      axis.title=element_text(size=11, color='#999999'))
    
	Dplots[[k]] <- gp

# Hypotheses: single dark traits are (negatively) associated with pro-social choice, but not incrementally over D
  
  combis <- c('N', 'M', 'P', 'S') 
  
# zero order
  
  ORs <- vector()
  ORs.u <- vector()
  ORs.l <- vector()
  
  #loop through dark traits
  for(i in 1:length(combis)){
    
    PRED <- combis[i]
    formula <- paste0('GAME ~ ', PRED)
    mod <- glm(formula, family="binomial", data = data)
    summary(mod)
    
    ORs[i] <- round(exp(coefficients(mod))[PRED],2)
    ORs.l[i] <- round(exp(confint(mod, level=CIlev))[PRED,1],2)
    ORs.u[i] <- round(exp(confint(mod, level=CIlev))[PRED,2],2)
  }
  
  df1 <- data.frame(combis, ORs, ORs.l, ORs.u)
  
# incremental effects
  
  ORs <- vector()
  ORs.u <- vector()
  ORs.l <- vector()
  
  DORs <- vector()
  DORs.u <- vector()
  DORs.l <- vector()
  
  #loop through dark traits
  for(i in 1:length(combis)){
    
    PRED <- combis[i]
    formula <- paste0('GAME ~ D+', PRED)
    mod <- glm(formula, family="binomial", data = data)
    summary(mod)
    
    ORs[i] <- round(exp(coefficients(mod))[PRED],2)
    ORs.l[i] <- round(exp(confint(mod, level=CIlev))[PRED,1],2)
    ORs.u[i] <- round(exp(confint(mod, level=CIlev))[PRED,2],2)
    
    DORs[i] <- round(exp(coefficients(mod))['D'],2)
    DORs.l[i] <- round(exp(confint(mod, level=CIlev))['D',1],2)
    DORs.u[i] <- round(exp(confint(mod, level=CIlev))['D',2],2)
    
  }
    
  df2 <- data.frame(combis, ORs, ORs.l, ORs.u)
  
  df1$group <- "DT zero-order"
  df2$group <- "DT (controlling for D)"
  
  df3 <- data.frame(combis, DORs, DORs.l, DORs.u)
  df3$group <- "D (controlling for DT)"
  names(df3) <- sub("DOR", "OR", names(df3))
  
  df = rbind(df1,df2,df3)
  
  # save all results to file for supplement
  sink("regressions.txt", append=TRUE) 
  print(paste0("*********", game, "*********"))
  print(df)
  sink()

  # create figure
  dotCOLS = c("#a6d8f0","#f9b282","#79D2A6")
  barCOLS = c("#008fd5","#de6b35", "#2D8659")
  
    p <- ggplot(df, aes(x=ORs, y=combis, xmin=ORs.l, xmax=ORs.u, col=group,fill=group)) + 
    geom_linerange(size=2.5,position=position_dodge(width = 0.25)) +
    geom_vline(xintercept=1, lty=2, size=0.8, color='#888888') +
    geom_point(size=3, shape=c(21,21,21,21,22,22,22,22,24,24,24,24), colour="white", stroke = 1.2,position=position_dodge(width = 0.25)) +
    scale_fill_manual(values=barCOLS)+
    scale_color_manual(values=dotCOLS)+
    ggtitle(gamename)+
    scale_y_discrete(name="dark tetrad trait") +
    scale_x_continuous(name="Odds ratio", limits = c(0.2, 1.67), breaks = c(.40,.60,.80,1,1.25,1.67) )+
    theme_minimal()+
    theme(legend.position="none")+
    geom_vline(xintercept = OR.D, linetype="dotted", 
               color = "#008fd5", size=0.8) +
    theme(
      plot.title = element_text(hjust = 0.5, size=13),
      plot.background = element_blank(),
      panel.grid.major = element_line(color='#cccccc'),
      panel.grid.minor = element_blank(),
      panel.border = element_blank(),
      axis.text=element_text(size=9, color='#999999'),
      axis.title=element_text(size=11, color='#999999'))

  Incplots[[k]] <- p
  
}

# combine single plots into joint figure across all studies

# Figure 1: zero-order effect of D

all<-grid.arrange(Dplots[[1]],Dplots[[2]], Dplots[[3]], Dplots[[4]], Dplots[[5]], Dplots[[6]], Dplots[[7]], Dplots[[8]], Dplots[[9]], Dplots[[10]],  nrow=5, ncol=2)

ggsave(paste0("Dzeroorder.pdf"), plot=all, width = 2000, height = 5000, dpi = 300, units = "px", device='pdf')
ggsave(paste0("Dzeroorder.png"), plot=all, width = 2000, height = 5000, dpi = 300, units = "px", device='png')

# Figure 2: zero-order effects of dark traits and incremental effects of dark traits (and D)

all2<-grid.arrange(Incplots[[1]],Incplots[[2]], Incplots[[3]], Incplots[[4]], Incplots[[5]], Incplots[[6]], Incplots[[7]], Incplots[[8]], Incplots[[9]], Incplots[[10]],  nrow=5, ncol=2)

ggsave(paste0("IncPlots.pdf"), plot=all2, width = 2000, height = 5000, dpi = 300, units = "px", device='pdf')
ggsave(paste0("IncPlots.png"), plot=all2, width = 2000, height = 5000, dpi = 300, units = "px", device='png')
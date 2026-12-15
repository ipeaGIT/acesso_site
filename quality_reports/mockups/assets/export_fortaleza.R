suppressMessages({library(aopdata); library(sf); library(data.table); library(jsonlite)})
out <- commandArgs(TRUE)[1]
pt <- read_access(city="for", mode="public_transport", peak=TRUE, year=2019, geometry=TRUE, showProgress=FALSE)
wk <- read_access(city="for", mode="walk", year=2019, geometry=FALSE, showProgress=FALSE)
setDT(wk); wk <- wk[, .(id_hex, CMAET15_walk = CMAET15)]
d <- merge(pt, wk, by="id_hex")
d <- d[d$P001 > 0 & !is.na(d$CMATT60), ]
d <- st_transform(d, 31984)
bb <- st_bbox(d); W <- 1000; sc <- W/(bb$xmax-bb$xmin); H <- ceiling((bb$ymax-bb$ymin)*sc)
pts <- vapply(st_geometry(d), function(g){ m <- st_coordinates(g)[,1:2]; m <- m[-nrow(m),,drop=FALSE]
  paste(sprintf("%.1f,%.1f",(m[,1]-bb$xmin)*sc,(bb$ymax-m[,2])*sc),collapse=" ")}, "")
cl <- function(x, rev=FALSE){ x[!is.finite(x)] <- NA; q <- unique(quantile(x, seq(0,1,length.out=7), na.rm=TRUE))
  k <- findInterval(x, q[2:(length(q)-1)]); if(rev) k <- max(k, na.rm=TRUE)-k; k[is.na(k)] <- 0; list(k=k, q=round(q,1)) }
v <- list(jobs = cl(d$CMATT60), health = cl(d$TMISA, rev=TRUE), school = cl(d$CMAET15_walk), income = cl(d$R003))
cen <- st_coordinates(st_centroid(st_geometry(d))); top <- which.max(d$CMATT60)
res <- list(w=W, h=H, p=pts, n=nrow(d),
  cls=lapply(v, `[[`, "k"), breaks=lapply(v, `[[`, "q"),
  origin=list(x=round((cen[top,1]-bb$xmin)*sc,1), y=round((bb$ymax-cen[top,2])*sc,1), jobs=d$CMATT60[top], share=round(d$CMATT60[top]/max(d$T001, na.rm=TRUE),3)),
  total_jobs = sum(d$T001, na.rm=TRUE))
writeLines(paste0("window.FORTALEZA=", toJSON(res, auto_unbox=TRUE, digits=NA), ";"), out)
cat("n", nrow(d), "H", H, "topjobs", d$CMATT60[top], "totaljobs", sum(d$T001,na.rm=TRUE), "\n")
print(lapply(v, `[[`, "q"))

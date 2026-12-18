# Export one hex accessibility map per city as a compact SVG for the ripple hero.
# Jobs reachable in 60 min by public transport, morning peak, 2019 (aopdata).
# Hexes are <use> of one symbol, grouped into rings by distance from the highest-access hex
# (g.r0 ... g.r{N-1}) so the ripple animates ~24 groups instead of thousands of polygons.
# Usage: Rscript export_cities.R static/img/maps for,spo,rio,rec,cur
# Writes <city>_jobs.svg plus cities.json (peak hex x/y and job count, for the hero front matter).
suppressMessages({library(aopdata); library(sf); library(data.table); library(jsonlite)})
args <- commandArgs(TRUE); outdir <- args[1]; cities <- strsplit(args[2], ",")[[1]]
W <- 1000; H <- 832; NR <- 24
pal <- c("#F1EDE4","#DCE3E6","#BFCBD1","#8FA5B1","#4D6D7E","#003049")
meta <- list()
for (cc in cities) {
  d <- read_access(city=cc, mode="public_transport", peak=TRUE, year=2019, geometry=TRUE, showProgress=FALSE)
  d <- d[d$P001 > 0 & !is.na(d$CMATT60), ]
  utm <- 32700 + floor((st_coordinates(st_centroid(st_union(st_geometry(d))))[1] + 180) / 6) + 1
  d <- st_transform(d, utm)
  bb <- st_bbox(d); sc <- min(W/(bb$xmax-bb$xmin), H/(bb$ymax-bb$ymin))
  ox <- (W - (bb$xmax-bb$xmin)*sc)/2; oy <- (H - (bb$ymax-bb$ymin)*sc)/2
  cen <- st_coordinates(st_centroid(st_geometry(d)))
  X <- ox + (cen[,1]-bb$xmin)*sc; Y <- oy + (bb$ymax-cen[,2])*sc
  # hex symbol from the first hex, relative to its centroid
  m <- st_coordinates(st_geometry(d)[[1]])[,1:2]; m <- m[-nrow(m),,drop=FALSE]
  hx <- paste(sprintf("%.2f,%.2f", (m[,1]-cen[1,1])*sc, -(m[,2]-cen[1,2])*sc), collapse=" ")
  q <- unique(quantile(d$CMATT60, seq(0,1,length.out=7), na.rm=TRUE))
  k <- findInterval(d$CMATT60, q[2:(length(q)-1)])
  top <- which.max(d$CMATT60)
  dist <- sqrt((X-X[top])^2 + (Y-Y[top])^2); ring <- pmin(NR-1, floor(dist/max(dist)*NR))
  dt <- data.table(X, Y, k, ring)[order(ring, k)]
  body <- dt[, .(s = paste0('<g fill="', pal[k[1]+1], '">',
                   paste(sprintf(paste0('<use href="#h-', cc, '" x="%.1f" y="%.1f"/>'), X, Y), collapse=""), '</g>')), by=.(ring, k)]
  rings <- body[, .(s = paste0('<g class="r', ring[1], '">', paste(s, collapse=""), '</g>')), by=ring]
  svg <- paste0('<svg xmlns="http://www.w3.org/2000/svg" viewBox="-10 -10 ', W+20, ' ', H+20, '">',
    '<defs><polygon id="h-', cc, '" points="', hx, '" stroke="#FAF8F3" stroke-width="', round(max(0.6, min(1.4, 18*sc/50)),2), '"/></defs>',
    paste(rings$s, collapse=""), '</svg>')
  writeLines(svg, file.path(outdir, paste0(cc, "_jobs.svg")), useBytes=TRUE)
  meta[[cc]] <- list(n=nrow(d), x=round(X[top],1), y=round(Y[top],1), jobs=d$CMATT60[top],
                     scale_m_per_px=round(1/sc,1), bytes=file.size(file.path(outdir, paste0(cc, "_jobs.svg"))))
  cat(cc, "n", nrow(d), "bytes", meta[[cc]]$bytes, "topjobs", d$CMATT60[top], "\n")
}
writeLines(toJSON(meta, auto_unbox=TRUE, pretty=TRUE), file.path(outdir, "cities.json"))

# Variable to analize (variance=1,lenght-scale=2,std_noise=3)
piv = 2

folder1 = "../Results/error_rbf3.dat"
folder2 = "../Results/error_matern323.dat"
folder3 = "../Results/error_matern523.dat"

set terminal tikz size 16,5.5
set output "TexFiles/std3.tex"
set grid
set rmargin 0
set lmargin 2
set logscale y
set format y "$10^{%L}$"

set multiplot layout 1,3
set key maxrows 1 at 70,50
set key box width 2 height 0.8 samplen 3 spacing 1.2 font ",8"

# First plot
set xlabel 'Number of sensors' font ",8"
set ylabel rotate by 90 'Average Temperature Error (K)' font ",8"
set ytics font ",8"
set xtics font ",8"

plot [:30][] folder1 u 1:2 w lp pt 6 lc 6 t 'Error, $E_{BQ}$',\
             folder1 u 1:(2*$3) w l dt 2 lc 7 t 'Uncertainty, $2\sigma_{\overline {T}}$'

# Second plot
unset key
unset ylabel #no escribir titulo de eje
set format y '' #no escribir numeros

plot [:30][] folder2 u 1:2 w lp pt 6 lc 6 t 'Error, $E_{BQ}$',\
             folder2 u 1:(2*$3) w l dt 2 lc 7 t 'Uncertainty, $2\sigma_{\overline {T}}$'


# Third plot
unset ylabel #no escribir titulo de eje
set format y '' #no escribir numeros

plot [:30][] folder3 w lp pt 6 lc 6 t 'Error, $E_{BQ}$',\
             folder3 u 1:(2*$3) w l dt 2 lc 7 t 'Uncertainty, $2\sigma_{\overline {T}}$'


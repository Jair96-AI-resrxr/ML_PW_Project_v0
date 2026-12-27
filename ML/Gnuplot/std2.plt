# Variable to analize (variance=1,lenght-scale=2,std_noise=3)
piv = 2

# Plot for l = 5: error2.dat
folder1 = "../Results/std_rbf2.dat"
folder2 = "../Results/std_matern322.dat"
folder3 = "../Results/std_matern522.dat"

set terminal tikz size 11,5.5
set output "TexFiles/std2.tex"
set grid
set rmargin 0
set lmargin 2

set multiplot layout 1,3
set key box
set key right top
set key width 5 height 1 spacing 1.2 font ",6"

# First plot
set title 'RBF using $l = 5.0$' font ",8"
set xlabel 'Number of sensors' font ",8"
set ylabel rotate by 90 'Error $(K)$' font ",8"
set ytics font ",8"
set xtics font ",8"
set logscale y
plot [:30][] folder1 u 1:2 w l dt 1 lc -1 t '$E_{BQ}$',\
             folder1 u 1:($2+2*$3) w l dt 2 lc -1 t '$E_{BQ}+2\sigma_{\overline {T}}$'

# Second plot
set title 'Matérn 3/2 using $l = 5.0$' font ",8"
unset ylabel #no escribir titulo de eje
set format y '' #no escribir numeros

plot [:30][] folder2 u 1:2 w l dt 1 lc -1 t '$E_{BQ}$',\
             folder2 u 1:($2+2*$3) w l dt 2 lc -1 t '$E_{BQ}+2\sigma_{\overline {T}}$'


# Third plot
set title 'Matérn 5/2 using $l = 5.0$' font ",8"
unset ylabel #no escribir titulo de eje
set format y '' #no escribir numeros

plot [:30][] folder3 u 1:2 w l dt 1 lc -1 t '$E_{BQ}$',\
             folder3 u 1:($2+2*$3) w l dt 2 lc -1 t '$E_{BQ}+2\sigma_{\overline {T}}$'


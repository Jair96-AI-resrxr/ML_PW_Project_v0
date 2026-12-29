# Variable to analize (variance=1,lenght-scale=2,std_noise=3)
piv = 2

# Colors and shapes
array color[5] = ["#ff471a", "#377eb8", "#339966", "#993399", "#ff9900"]
array shape[5] = [4,6,8,12,18]

n = int(system("head -1 theta.dat")) # Number of experiments
array vector[n]
do for [i=1:n] {
    line = system(sprintf("sed -n '%dp' theta.dat", i+1))
    vector[i] = real(word(line,piv))
}

folder = "../Results/error_matern32"
set terminal tikz size 16,5.5
set output "TexFiles/err_rmse_matern32.tex"
set grid
set rmargin 6
set xtics 5 font ",8"
set ytics font ",8"
set logscale y
set format y "$10^{%L}$"

set multiplot layout 1,2
set key maxrows 1 at 73,100
set key box width 5 height 0.8 samplen 2 spacing 1.2 font ",8"

# First plot
set xlabel 'Number of sensors' font ",8"
set ylabel rotate by 90 '$E_{BQ}$ (K)' font ",8"
plot [:30][] for [i=1:n] folder.i.".dat" \
                        u 1:2 w lp lc rgb color[i] pt (shape[i]) \
                        t sprintf("$l_{%d}=%.1f$", i, vector[i])
                    
# Second plot
unset key
set ylabel rotate by 90 'RMSE (K)' font ",8"
# set format y '' #no escribir numeros

plot [:30][] for [i=1:n] folder.i.".dat" \
                        u 1:4 w lp lc rgb color[i] pt (shape[i]) \
                        t sprintf("$l_{%d}=%.1f$", i, vector[i])


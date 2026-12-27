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

folder1 = "../Results/std_rbf"
folder2 = "../Results/std_matern32"
folder3 = "../Results/std_matern52"
set terminal tikz size 14,7
set output "TexFiles/std.tex"
set grid
set rmargin 0
set lmargin 2

set multiplot layout 1,3
set key box
set key right top
set key width 4 height 1 spacing 1.2 font ",6"

# First plot
set xlabel 'Number of Observations' font ",8"
set title 'Posterior $\sigma_{\overline {T}}$' font ",8"
# set ylabel rotate by 90 'Temperature $(K)$'
set ytics 0.1 font ",9"
set xtics font ",9"
plot [:30][:0.5] for [i=1:n] folder1.i.".dat" \
                        u 1:3 w lp lc rgb color[i] pt (shape[i]) \
                        t sprintf("$l_{%d}=%.1f$", i, vector[i])

# Second plot
unset ylabel #no escribir titulo de eje
set format y '' #no escribir numeros

plot [:30][:0.5] for [i=1:n] folder2.i.".dat" \
                        u 1:3 w lp lc rgb color[i] pt (shape[i]) \
                        t sprintf("$l_{%d}=%.1f$", i, vector[i])


# Third plot
unset ylabel #no escribir titulo de eje
set format y '' #no escribir numeros

plot [:30][:0.5] for [i=1:n] folder3.i.".dat" \
                        u 1:3 w lp lc rgb color[i] pt (shape[i]) \
                        t sprintf("$l_{%d}=%.1f$", i, vector[i])


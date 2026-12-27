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

folder = "../Results/error"
set terminal tikz size 11,5.5
set output "TexFiles/err_rmse.tex"
set grid
set rmargin 0
set xtics 5 font ",8"
set ytics 2 font ",8"

set multiplot layout 1,2
set key box
set key right top
set key width 4 height 1 spacing 1.2 font ",6"

# First plot
set xlabel 'Number of Observations' font ",8"
set title 'Regret of $\overline {T}$' font ",8"
plot [:30][:20] for [i=1:n] folder.i.".dat" \
                        u 1:2 w lp lc rgb color[i] pt (shape[i]) \
                        t sprintf("$l_{%d}=%.1f$", i, vector[i])
#,\
#for [i=1:n] folder.i.".dat" \
#u 1:($2-$3):($2+$3) w filledcu t''
                    
# Second plot
set title 'RMSE' font ",8"
unset ylabel #no escribir titulo de eje
set format y '' #no escribir numeros

plot [:30][:20] for [i=1:n] folder.i.".dat" \
                        u 1:4 w lp lc rgb color[i] pt (shape[i]) \
                        t sprintf("$l_{%d}=%.1f$", i, vector[i])

n = 8 # Number of experiments
array l[n] = [1.0,1.5,2.0,2.5,3.0,4.0,5.0,6.0]
folder = "../Results/error"
set terminal tikz size 9.5,8.5
set output "TexFiles/error.tex"
set grid
set key box
set key right top
set key width 3 height 1 spacing 1.2 font ",8"
set xlabel 'Number of Observations'
set ylabel rotate by 90 '$\arrowvert \overline{T_{FEM}} - \overline{T_{GP}} \arrowvert$'
plot [:30][] for [i=1:n] folder.i.".dat" \
                        u 1:2 w lp lc -1 pt 2+i \
                        t sprintf("$l_{%d}=%.1f$", i, l[i])




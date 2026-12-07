# Variable to analize (variance=1,lenght-scale=2,std_noise=3)
piv = 2

n = int(system("head -1 theta.dat")) # Number of experiments
array vector[n]
do for [i=1:n] {
    line = system(sprintf("sed -n '%dp' theta.dat", i+1))
    vector[i] = real(word(line,piv))
}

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
                        u 1:2 w lp lc 2*i pt 2*i \
                        t sprintf("$l_{%d}=%.1f$", i, vector[i])




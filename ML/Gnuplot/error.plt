set terminal tikz size 9.5,8.5
set output "TexFiles/error.tex"
set grid
set key box
set key right top
set key width 3 height 1 spacing 1.2 font ",8"
set xlabel 'Number of Observations'
set ylabel rotate by 90 '$\arrowvert \overline{T_{FEM}} - \overline{T_{GP}} \arrowvert$'
plot [:30][] '../Results/error0.dat' u 1:2 w l lt -1 t'$l_1=1.0$',\
          '../Results/error1.dat' u 1:2 w lp lc -1 pt 3 t'$l_2=1.5$',\
          '../Results/error2.dat' u 1:2 w lp lc -1 pt 5 t'$l_3=2.0$',\
          '../Results/error3.dat' u 1:2 w lp lc -1 pt 7 t'$l_4=2.5$',\
          '../Results/error4.dat' u 1:2 w lp lc -1 pt 9 t'$l_5=3.0$',\
          '../Results/error5.dat' u 1:2 w lp lc -1 pt 11 t'$l_6=4.0$',\
          '../Results/error6.dat' u 1:2 w lp lc -1 pt 13 t'$l_7=5.0$',\
          '../Results/error7.dat' u 1:2 w lp lc -1 pt 15 t'$l_8=6.0$'




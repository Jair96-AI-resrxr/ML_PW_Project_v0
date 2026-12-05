D = 1.32;
L = D/Sqrt(3.0);
ref = 0.1;

x = {0.5*L,L,2*L,2.5*L,3.5*L,4*L};
y = {0*D,0.5*D,1.0*D,1.5*D,2.0*D,2.5*D};

Point(1) = {x[0],-y[5], 0, ref};
Point(2) = {x[0],-y[1], 0, ref};
Point(3) = {x[0], y[1], 0, ref};
Point(4) = {x[0], y[5], 0, ref};

Point(5) = {x[1],-y[4], 0, ref};
Point(6) = {x[1], y[0], 0, ref};
Point(7) = {x[1], y[4], 0, ref};

Point(8) = {x[2],-y[4], 0, ref};
Point(9) = {x[2], y[4], 0, ref};

Point(10) = {x[3],-y[3], 0, ref};
Point(11) = {x[3], y[3], 0, ref};

Point(12) = {x[4],-y[3], 0, ref};
Point(13) = {x[4],-y[1], 0, ref};
Point(14) = {x[4], y[1], 0, ref};
Point(15) = {x[4], y[3], 0, ref};

Point(16) = {x[5],-y[2], 0, ref};
Point(17) = {x[5], y[0], 0, ref};
Point(18) = {x[5], y[2], 0, ref};

//+ ------------- This is half of the domain

Point(19) = {-x[0],-y[5], 0, ref};
Point(20) = {-x[0],-y[1], 0, ref};
Point(21) = {-x[0], y[1], 0, ref};
Point(22) = {-x[0], y[5], 0, ref};

Point(23) = {-x[1],-y[4], 0, ref};
Point(24) = {-x[1], y[0], 0, ref};
Point(25) = {-x[1], y[4], 0, ref};

Point(26) = {-x[2],-y[4], 0, ref};
Point(27) = {-x[2], y[4], 0, ref};

Point(28) = {-x[3],-y[3], 0, ref};
Point(29) = {-x[3], y[3], 0, ref};

Point(30) = {-x[4],-y[3], 0, ref};
Point(31) = {-x[4],-y[1], 0, ref};
Point(32) = {-x[4], y[1], 0, ref};
Point(33) = {-x[4], y[3], 0, ref};

Point(34) = {-x[5],-y[2], 0, ref};
Point(35) = {-x[5], y[0], 0, ref};
Point(36) = {-x[5], y[2], 0, ref};

//External lines
Line(1) = {1,5};
Line(2) = {5,8};
Line(3) = {8,10};
Line(4) = {10,12};
Line(5) = {12,16};
Line(6) = {16,13};
Line(7) = {13,17};
Line(8) = {17,14};
Line(9) = {14,18};
Line(10) = {18,15};
Line(11) = {15,11};
Line(12) = {11,9};
Line(13) = {9,7};
Line(14) = {7,4};
Line(15) = {4,22};
Line(16) = {22,25};
Line(17) = {25,27};
Line(18) = {27,29};
Line(19) = {29,33};
Line(20) = {33,36};
Line(21) = {36,32};
Line(22) = {32,35};
Line(23) = {35,31};
Line(24) = {31,34};
Line(25) = {34,30};
Line(26) = {30,28};
Line(27) = {28,26};
Line(28) = {26,23};
Line(29) = {23,19};
Line(30) = {19,1};

//Internal lines
Line(31) = {2,6};
Line(32) = {6,3};
Line(33) = {3,21};
Line(34) = {21,24};
Line(35) = {24,20};
Line(36) = {20,2};

Line Loop(1) = {1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30};
Line Loop(2) = {31,32,33,34,35,36};

Plane Surface(1) = {1,2};

//Physical Line("D1") = {31,32,33,34,35,36}; // Dirichlet condition

Physical Line("N1") = {5,6,7,8,9,10,21,22,23,24,25,31,32,33,34,35,36}; // Adiabatic condition
Physical Line("R1") = {11,12,13,14,15,16,17,18,19,20}; // Radiative condition
Physical Line("S1") = {1,2,3,4,26,27,28,29,30}; // Effective Conductive condition
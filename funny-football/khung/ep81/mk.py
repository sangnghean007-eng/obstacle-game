# film.js = ep80's film (its men, cameras and scenes are the library) + film81.js; only the scenes of at81 stay
import os; s = open('../ep80/film.js').read().replace("'ML_4', ", "'ML_4', 'ML_5', 'PS_1', 'PS_2', 'PS_3', 'SI_4', 'SI_5', ", 1); open('film.js', 'w').write("// Ep81: made by mk.py from ../ep80/film.js (library) and film81.js: edit film81.js\n" + s + '\n' + open('film81.js').read())

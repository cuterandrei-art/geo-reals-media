# Short 2: toata batalia in 40 de secunde
L=[
('y1','J',330,"Forty-two countries fight. The more people you rule, the harder you push. Pick a winner.",dict(cam=(9,50,1.2),gap=.7)),
('y2','J',2662,"Germany, the favourite, is out.",dict(gap=.5)),
('y3','J',3330,"The Netherlands takes over. Nobody picked the Netherlands.",dict(cam=(9,50.5,1.2),gap=.7)),
('y4','J',5400,"Then Spain. Spain looks unstoppable.",dict(cam=(7,48.5,1.2),gap=.8)),
('y5','J',7050,"Hold on. What is that in the middle?",dict(cam=(9,50.5,1.6),spot='LUX',gap=.35)),
('y6','J',7884,"That is Luxembourg. The first country I eliminated.",dict(cam=(8,50,1.2),gap=.8)),
('y7','J',10745,"Spain falls. Ukraine falls.",dict(gap=.7)),
('y8','J',12279,"Luxembourg wins. The full trial explains how.",dict(gap=.9)),
]
HEAD=[(0,'y2',"PICK A WINNER","42 countries, population is power"),('y2','y5',"WHO TAKES EUROPE?","42 countries, population is power"),('y5','y8',"WHAT IS THAT?","42 countries, population is power"),('y8',None,"LUXEMBOURG WINS","the first country eliminated")]
CUES=[('y1','battle1',0),('y3','battle2',0),('y5','battle3',0)]
END=12420

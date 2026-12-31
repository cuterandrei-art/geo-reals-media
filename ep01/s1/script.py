# Short 1: Luxemburg, prima tara eliminata, cere recurs. (id, cine, tick, text, optiuni); src = replica refolosita din episodul lung
L=[
('x1','J',560,"Luxembourg was the first country out. Remember that.",dict(cam=(8,50.2,2.7),spot='LUX',gap=.25)),
('a2l','LUX',640,"I would like to appeal.",dict(gap=.15)),
('a2j','J',700,"Noted. Next.",dict(cam=(9,50.5,1.2),gap=.9)),
('b1l','LUX',2700,"Is it my turn?",dict(gap=.12)),
('b1j','J',2790,"No.",dict(gap=.8)),
('b7l','LUX',3700,"And me?",dict(gap=.12)),
('b7j','J',3800,"Sit down, Luxembourg.",dict(gap=.6)),
('x2','J',5960,"Then the Dutch empire fell. And in this court, every prisoner gets one appeal.",dict(cam=(6,51.2,2.0),gap=.3)),
('e1l','LUX',6060,"Your Honour. About that appeal.",dict(spot='LUX',gap=.15)),
('x3','J',6090,"Fine. Granted. Try not to embarrass the court.",dict(cam=(7,50.2,2.5),spot='LUX',gap=.8)),
('e3','J',6380,"Wait. Six million people? Luxembourg, what are you doing?",dict(gap=.12)),
('e3l','LUX',6430,"Commuting.",dict(gap=.6)),
('x4','J',7470,"Berlin falls. That is the country that threw it out.",dict(cam=(8,51,1.6),gap=.35)),
('x5','J',7884,"London falls.",dict(cam=(4,51,1.35),gap=.45)),
('x6','J',8180,"New leader. Luxembourg. Two hundred and forty million people.",dict(gap=.35)),
('x7','J',8900,"Three countries are left to stop it. Who wins? The full trial is on the channel.",dict(cam=(7,48,1.2),gap=.5)),
]
HEAD=[(0,'x2',"FIRST COUNTRY OUT","41 countries to go"),('x2','x3',"ONE APPEAL EACH","the law of this court"),('x3','x7',"APPEAL GRANTED","687,000 people vs Europe"),('x7',None,"CAN ANYONE STOP IT?","full trial on the channel")]
CUES=[('x1','tension',0),('x2','battle2',0),('x3','game1',0),('x4','battle1',0),('x7','tension',0)]
END=9080

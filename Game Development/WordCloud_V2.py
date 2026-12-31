
import pygame
import sys
import random
import time
import Words
from os import environ
from sys import platform as _sys_platform

# def platform():
# 	if 'ANDROID_ARGUMENT' in environ:
# 		return "android"
# 	elif _sys_platform in ('linux','linux2','linux3'):
# 		return "linux"
# 	elif _sys_platform in ('win32','cygwin'):
# 		return "win"

pygame.init()

# if platform()=="android":
#     path="/data/data/org.test.pgame/files/app/"
# elif platform()=="linux":
#     path="./"

# Debug configuration
DEBUG = True

def debug_log(*args):
    if DEBUG:
        print(*args)

def NewWord():
	global word_x, word_y,text,choosen_word,press_word,word_caption
	word_x=random.randint(150,600)
	word_y=0
	press_word=''
	choosen_word=random.choice(Words.list)
	#choosen_word=random.choice(WORDS)
	text=font.render(choosen_word,True,black)

	word_caption = wfont.render(choosen_word, True, red)

def UpdateWordFont(new_font):
    global font, text

    if font != new_font:
        font = new_font

        if press_word:
            text = font.render(press_word, True, blue)
        else:
            text = font.render(choosen_word, True, black)
	
#variables
x=900
y=600

FPS = 60
clock = pygame.time.Clock()

#speed=0.5
score=0
lcnt=0
MAX_CONTINUES=3
debug_log("1st lcnt")

# Difficulty configuration
DIFFICULTY_SPEEDS = {
    "beginner": 1.0,
    "intermediate": 2.0,
    "master": 3.5
}

difficulty = "beginner"

speed = DIFFICULTY_SPEEDS[difficulty]

#colors
red=(255,0,0)
green=(0,255,0)
blue=(0,0,255)
black=(0,0,0)

#words
# Cached fonts
FONTS = {
    45: pygame.font.SysFont("ComicSansMs", 45),
    35: pygame.font.SysFont("ComicSansMs", 35),
    25: pygame.font.SysFont("ComicSansMs", 25)
}

font = FONTS[45]
wfont = pygame.font.SysFont("Cambria", 40)

# font=pygame.font.SysFont("ComicSansMs",45)
# wfont=pygame.font.SysFont("Cambria",40)
text1=font.render("Hit SPACE To Try Again..",True,red)
text2=wfont.render("Press 'y' to continue..",True,blue)
text3=wfont.render("Continue limit exceeded..starting again",True,black)
award=wfont.render("You crossed the level..",True,blue)
#screen
win=pygame.display.set_mode((x,y))
pygame.display.set_caption("Burst the word cloud")

#Logo
logo=pygame.image.load("ic.png").convert_alpha()
bg1=pygame.image.load("bg1.png").convert()
bg2=pygame.image.load("bg2.png").convert()
bg3=pygame.image.load("bg3.png").convert()
bg4=pygame.image.load("bg4.jpg").convert()
bg5=pygame.image.load("bg5.jpg").convert()
cloud=pygame.image.load("clipart.png").convert_alpha()
blast=pygame.image.load("blast.gif").convert_alpha()
pygame.display.set_icon(logo)

# Explosion configuration
EXPLOSION_DURATION = 150  # milliseconds

explosion_active = False
explosion_start = 0

explosion_x = 0
explosion_y = 0

#For Testing
debug_log("Screen size:", win.get_size())
debug_log("Background 1:", bg1.get_size())
debug_log("Background 2:", bg2.get_size())
debug_log("Background 3:", bg3.get_size())
debug_log("Cloud size:", cloud.get_size())
debug_log("Explosion size:", blast.get_size())

#Sounds & Music
pygame.mixer.music.load("PUBG.mp3")
effect1=pygame.mixer.Channel(0)
effect1.set_volume(0.2)
effect2=pygame.mixer.Channel(1)
effect2.set_volume(0.2)
blast_sound=pygame.mixer.Sound("boom.wav")
lost_sound=pygame.mixer.Sound("loss1.wav")
pygame.mixer.music.set_volume(0.3)
pygame.mixer.music.play()

NewWord()
#To continuosly run the game loop
while True:

	dt = min(clock.tick(FPS) / 1000.0, 0.05)
	word_y+=speed*dt*FPS
	draw_y = round(word_y)

	if pygame.time.get_ticks() % 1000 < 17:
		debug_log("FPS:", round(clock.get_fps(), 1))

	debug_log("Inside while loop",speed)
	if (score>=50 and score<100):
		debug_log("Inside score>=50 and score<100")
		if score<55:
			debug_log("Speed after 50 :",speed)
			pygame.display.update()
			win.blit(award,(200,300))
			pygame.display.update()
			time.sleep(1)
			score=55
		win.blit(bg2,(0,0))
		UpdateWordFont(FONTS[35])
		win.blit(cloud,(word_x-35,draw_y-30))
	elif (score>=150 and score<250):
		debug_log("Inside score>=150 and score<250")
		if score<155:
			debug_log("Speed after 150 :",speed)
			pygame.display.update()
			win.blit(award,(200,300))
			pygame.display.update()
			time.sleep(1)
			score=155
			#speed=1.5
		win.blit(bg3,(0,0))
		UpdateWordFont(FONTS[25])
		win.blit(cloud,(word_x-40,draw_y-40))

	# elif (score>=250 and score<350):
	# 	if score<255:
	# 		debug_log("Speed after 250 :",speed)
	# 		pygame.display.update()
	# 		win.blit(award,(200,300))
	# 		pygame.display.update()
	# 		time.sleep(1)
	# 		score=255
	# 		#speed=1.5
	# 	win.blit(bg4,(0,0))
	# 	win.blit(cloud,(word_x-35,word_y-30))

	# elif (score>=350):
	# 	if score<355:
	# 		debug_log("Speed after 350 :",speed)
	# 		score=355
	# 		#speed=1.8
	# 	win.blit(bg5,(0,0))
	# 	win.blit(cloud,(word_x-35,word_y-30))

	else:
		debug_log("Inside else",speed)
		win.blit(bg1,(0,0))
		win.blit(cloud,(word_x-35,draw_y-30))
	win.blit(text,(word_x,draw_y))
	# Draw active explosion
	if explosion_active:
		elapsed = pygame.time.get_ticks() - explosion_start

		if elapsed < EXPLOSION_DURATION:
			win.blit(blast, (explosion_x, explosion_y))
		else:
			explosion_active = False
	#word_y+=speed*dt*FPS
	# word_caption=wfont.render(choosen_word,True,red)
	win.blit(word_caption,(15,50))
    
	for event in pygame.event.get():
		if event.type == pygame.QUIT:
			pygame.quit()
			sys.exit()
		elif (event.type==pygame.KEYDOWN):
			press_word+=pygame.key.name(event.key)
			if choosen_word.startswith(press_word):
				text=font.render(press_word,True,blue)
				if choosen_word==press_word:
					score+=len(choosen_word)
					effect1.play(blast_sound,maxtime=600)
					explosion_active=True
					explosion_start=pygame.time.get_ticks()

					explosion_x=word_x
					explosion_y=round(word_y)
					# win.blit(blast,(word_x,draw_y))
					# pygame.display.update()
					# time.sleep(0.10)
					# pygame.display.update()
					speed+=0.02
					debug_log("Inside innermost loop",speed)
					debug_log(draw_y)
					NewWord()
			else:
				text = font.render(press_word,True,red)
				press_word = ''
	score_caption=wfont.render(str(score),True,blue)
	win.blit(score_caption,(15,5))
	# Show remaining continues
	remaining = MAX_CONTINUES - lcnt

	continue_caption = wfont.render(
		f"Lives: {remaining}",
		True,
		blue
	)
	win.blit(continue_caption, (700, 5))
	
	if(word_y<y-5):
		pass
	else:
		count=pygame.mixer.Channel(1).get_busy()
		if count==1:
			pass
		else:
			effect2.play(lost_sound,maxtime=3000)
		win.blit(text1,(150,260))
		win.blit(text2,(150,360))
		pygame.display.update()
		event=pygame.event.wait()
		if(event.type==pygame.QUIT):
			pygame.quit()
			sys.exit()
		if(event.type==pygame.KEYDOWN and event.key==pygame.K_SPACE):
			score=0
			explosion_active = False
			speed=DIFFICULTY_SPEEDS[difficulty]
			UpdateWordFont(FONTS[45])
			NewWord()
			clock.tick(FPS)
			pygame.mixer.music.play()            
		if(event.type==pygame.KEYDOWN and event.key==pygame.K_y):
			debug_log("loss lcnt",lcnt)
			if lcnt==3:
				debug_log("inside new if")
				win.blit(text3,(50,150))
				explosion_active = False
				pygame.display.update()
				time.sleep(5)
				score=0
				speed=DIFFICULTY_SPEEDS[difficulty]
				UpdateWordFont(FONTS[45])
				NewWord()
				lcnt=0
				pygame.mixer.music.play()
			else:
				debug_log("inside new else")
				lcnt=lcnt+1
				debug_log("else lcnt",lcnt)
				NewWord()
				debug_log("ok")
				clock.tick(FPS)

	pygame.display.flip()
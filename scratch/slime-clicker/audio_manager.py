class AudioManager:
    def __init__(self):
        self.enabled = True
        print("Audio System Initialized (Skeletal)")

    def play_sound(self, name):
        if self.enabled:
            # In a real scenario, we'd use pygame.mixer.Sound(f'assets/sounds/{name}.wav').play()
            print(f"SFX: {name}")

    def play_music(self, name):
        if self.enabled:
            # pygame.mixer.music.load(f'assets/music/{name}.mp3')
            # pygame.mixer.music.play(-1)
            print(f"MUSIC: {name}")

from whisperx import load_model, load_align_model, align, load_audio


class Transcriber:
    def __init__(self, device="cpu", model_name="medium"):
        self.device = device
        self.model = load_model(model_name, device, language="ru")
        self.align_model, self.metadata = load_align_model(language_code="ru", device=device)

    def transcribe_with_timestamps(self, audio_path):
        if not audio_path.lower().endswith('.wav'):
            raise ValueError(" неподходящий формат, приведите файл к .wav")

        with open(audio_path, 'rb') as f:
            f.read(1024)  # посмотреть доступность файла

        audio = load_audio(audio_path)
        result = self.model.transcribe(audio, language="ru")
        aligned = align(result["segments"], self.align_model, self.metadata, audio, self.device)
        return aligned["word_segments"]


class PauseAnalyzer: # посмотреть длину пауз
    def __init__(self, word_segments):
        self.word_segments = word_segments

    def get_pauses(self):
        pauses = []
        #for i in range(len(self.word_segments) - 1):


    def get_transcript_with_pauses(self):



class DatabaseManager: # записать в бд пары

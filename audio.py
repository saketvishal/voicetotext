import whisper

# Choose a model size. 'small' or 'medium' are a good balance of speed/accuracy.
# The first time you run this, it downloads the model file.
model = whisper.load_model("small")


# lets try the file that i downloaded from audio databse
sample_db_audio_file = model.transcribe("84-121123-0010.flac")


# now lets try the file that i generate from text2speech
my_commands_file = model.transcribe("MyCommand.mp3")

# now lets try the file that i generate from site with indian accent
my_indian_commands_file = model.transcribe("CommandIndianAccent.m4a")


#lets print the result
print("sample audio file text is ")
print(sample_db_audio_file["text"])

print("my command text is ")
print(my_commands_file["text"])


print("my indian accent command text is ")
print(my_indian_commands_file["text"])
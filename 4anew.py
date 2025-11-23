# Re-import necessary libraries after code reset
import pandas as pd
import nltk
from collections import Counter
from tensorflow.keras.preprocessing.sequence import pad_sequences
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Embedding, LSTM, Dense
import numpy as np
nltk.download('punkt')
nltk.download('punkt_tab')

# Load data
df = pd.read_excel('Assignment 2 text.xlsx')

# Tokenize
tokenized_reviews = [nltk.word_tokenize(str(text).lower()) for text in df['review']]

# Build vocabulary
all_words = [word for doc in tokenized_reviews for word in doc]
count_words = Counter(all_words)
sorted_words = count_words.most_common()
vocab_to_int = {w: i + 1 for i, (w, _) in enumerate(sorted_words)}  # 0 for padding

# Index encode
text_int = [[vocab_to_int[word] for word in doc] for doc in tokenized_reviews]

# Label encode
label_map = {'restaurant': 1, 'movie': 0}
labels = df['label'].map(label_map).tolist()

# Train/test split
train_idx = df[(df['id'] >= 1) & (df['id'] <= 400)].index.tolist() + df[(df['id'] >= 501) & (df['id'] <= 900)].index.tolist()
test_idx = list(set(df.index) - set(train_idx))

x_train_raw = [text_int[i] for i in train_idx]
y_train = np.array([labels[i] for i in train_idx])
x_test_raw = [text_int[i] for i in test_idx]
y_test = np.array([labels[i] for i in test_idx])

# Pad sequences
maxlen = 80
x_train = pad_sequences(x_train_raw, maxlen=maxlen)
x_test = pad_sequences(x_test_raw, maxlen=maxlen)

# Model configs
embedding_dim = 40
max_features = len(vocab_to_int) + 1
batch_size = 20
epochs = 3

results = {}

# Model 1: Single LSTM layer
model1 = Sequential()
model1.add(Embedding(max_features, embedding_dim, input_length=maxlen))
model1.add(LSTM(32, dropout=0.2))
model1.add(Dense(1, activation='sigmoid'))
model1.compile(loss='binary_crossentropy', optimizer='adam', metrics=['accuracy'])
model1.fit(x_train, y_train, batch_size=batch_size, epochs=epochs, validation_data=(x_test, y_test))
loss1, acc1 = model1.evaluate(x_test, y_test, batch_size=batch_size)
results["Model 1"] = acc1

# Model 2: Two LSTM layers
model2 = Sequential()
model2.add(Embedding(max_features, embedding_dim, input_length=maxlen))
model2.add(LSTM(64, return_sequences=True))
model2.add(LSTM(64, dropout=0.2))
model2.add(Dense(1, activation='sigmoid'))
model2.compile(loss='binary_crossentropy', optimizer='adam', metrics=['accuracy'])
model2.fit(x_train, y_train, batch_size=batch_size, epochs=epochs, validation_data=(x_test, y_test))
loss2, acc2 = model2.evaluate(x_test, y_test, batch_size=batch_size)
results["Model 2"] = acc2

# Model 3: Three LSTM layers
model3 = Sequential()
model3.add(Embedding(max_features, embedding_dim, input_length=maxlen))
model3.add(LSTM(64, return_sequences=True))
model3.add(LSTM(32, return_sequences=True))
model3.add(LSTM(16, dropout=0.2))
model3.add(Dense(1, activation='sigmoid'))
model3.compile(loss='binary_crossentropy', optimizer='adam', metrics=['accuracy'])
model3.fit(x_train, y_train, batch_size=batch_size, epochs=epochs, validation_data=(x_test, y_test))
loss3, acc3 = model3.evaluate(x_test, y_test, batch_size=batch_size)
results["Model 3"] = acc3

# Print results
results_table = pd.DataFrame({
    "Model": list(results.keys()),
    "Test Accuracy": [f"{v*100:.2f}%" for v in results.values()]
})

results_table
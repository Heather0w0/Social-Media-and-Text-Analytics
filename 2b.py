import pandas as pd
import string
import nltk
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import LinearSVC
from sklearn.metrics import accuracy_score
from nltk.stem import WordNetLemmatizer
from nltk.corpus import stopwords

# 第一次运行时执行以下三行（只需一次）
nltk.download('punkt')
nltk.download('wordnet')
nltk.download('stopwords')

# 加载 Excel 文件（必须和这个脚本放在同一目录）
df = pd.read_excel("Assignment 2 text.xlsx", sheet_name="Sheet1")
df['review'] = df['review'].fillna('').astype(str)

# 文本预处理函数（小写 + 去标点 + 去停用词 + 词形还原）
lemmatizer = WordNetLemmatizer()
stop_words = set(stopwords.words('english'))


def preprocess(text):
    tokens = nltk.word_tokenize(text.lower())
    tokens = [t for t in tokens if t not in string.punctuation]
    tokens = [lemmatizer.lemmatize(t) for t in tokens if t not in stop_words]
    return ' '.join(tokens)


df['cleaned'] = df['review'].apply(preprocess)

# 划分训练集和测试集
train_df = df[(df['id'] >= 1) & (df['id'] <= 400) | (df['id'] >= 501) & (df['id'] <= 900)]
test_df = df[(df['id'] >= 401) & (df['id'] <= 500) | (df['id'] >= 901) & (df['id'] <= 1000)]

X_train_raw = train_df['cleaned'].values
y_train = train_df['label'].values
X_test_raw = test_df['cleaned'].values
y_test = test_df['label'].values

# 三种TF-IDF表示设置（都控制特征数在200以内）
vectorizers = {
    "TFIDF-1gram": TfidfVectorizer(stop_words='english', ngram_range=(1, 1), min_df=5, max_features=199),
    "TFIDF-1+2gram": TfidfVectorizer(stop_words='english', ngram_range=(1, 2), min_df=6, max_features=199),
    "tightened-df": TfidfVectorizer(stop_words='english', ngram_range=(1, 2), min_df=5, max_features=199),
}

# 四种模型
models = {
    "NB": MultinomialNB(),
    "Logit": LogisticRegression(max_iter=1000),
    "RF": RandomForestClassifier(n_estimators=50, max_depth=5, random_state=0),
    "SVM": LinearSVC()
}

# 记录每组准确率
result = {}

for vec_name, vec in vectorizers.items():
    X_train = vec.fit_transform(X_train_raw)
    X_test = vec.transform(X_test_raw)

    result[vec_name] = {}

    for model_name, model in models.items():
        model.fit(X_train, y_train)
        y_pred = model.predict(X_test)
        acc = accuracy_score(y_test, y_pred)
        result[vec_name][model_name] = round(acc * 100, 2)

# 输出准确率表格
accuracy_df = pd.DataFrame(result).T
print("✅ 模型准确率表格如下：")
print(accuracy_df)

# 保存为 CSV 文件
accuracy_df.to_csv("S6_2b_Accuracy_Table.csv", index=True)

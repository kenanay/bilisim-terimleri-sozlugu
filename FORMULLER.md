# 📐 Formül Referansı - AI, Programlama ve Algoritmalar

## 📚 Genel Bakış

Bu bölüm, yapay zeka, makine öğrenmesi, algoritmalar ve programlamada yaygın olarak kullanılan matematiksel formülleri içerir. Her formül detaylı açıklamalar, değişken tanımları ve kullanım örnekleri ile birlikte sunulmuştur.

## 🎯 Kapsam

### Kategoriler

1. **AI & Machine Learning**
   - Loss Functions (Kayıp Fonksiyonları)
   - Activation Functions (Aktivasyon Fonksiyonları)
   - Optimization (Optimizasyon)
   - Evaluation Metrics (Değerlendirme Metrikleri)
   - Regularization (Düzenleme)
   - Attention Mechanism (Dikkat Mekanizması)
   - Probability (Olasılık)
   - Similarity Metrics (Benzerlik Metrikleri)
   - Decision Trees (Karar Ağaçları)
   - Information Theory (Bilgi Teorisi)

2. **Algorithms & Data Structures**
   - Time Complexity (Zaman Karmaşıklığı)
   - Distance Metrics (Mesafe Metrikleri)

## 📋 Formül Listesi

### 🤖 AI & Machine Learning Formülleri

#### Loss Functions (Kayıp Fonksiyonları)

**1. Mean Squared Error (MSE)**
```
MSE = (1/n) Σ(yᵢ - ŷᵢ)²
```
- **Amaç:** Regresyon problemlerinde tahmin hatasını ölçmek
- **Kullanım:** Lineer regresyon, sinir ağı eğitimi
- **İlgili Terimler:** Machine Learning, Neural Network, Regression

**2. Cross-Entropy Loss**
```
L = -Σ yᵢ log(ŷᵢ)
```
- **Amaç:** Sınıflandırma modellerinde olasılık dağılımları arasındaki farkı ölçmek
- **Kullanım:** İmge sınıflandırma, NLP, ikili sınıflandırma
- **İlgili Terimler:** Classification, Neural Network, Softmax

#### Activation Functions (Aktivasyon Fonksiyonları)

**3. Sigmoid Function**
```
σ(x) = 1 / (1 + e⁻ˣ)
```
- **Amaç:** Girdiyi 0-1 aralığına dönüştürmek
- **Kullanım:** İkili sınıflandırma çıktı katmanı, LSTM kapı mekanizmaları
- **İlgili Terimler:** Neural Network, Logistic Regression

**4. ReLU (Rectified Linear Unit)**
```
f(x) = max(0, x)
```
- **Amaç:** Hesaplama verimliliğini korurken doğrusal olmayan özellik eklemek
- **Kullanım:** Derin sinir ağları gizli katmanları, CNN
- **İlgili Terimler:** Neural Network, Deep Learning

**5. Softmax Function**
```
softmax(xᵢ) = e^xᵢ / Σⱼ e^xⱼ
```
- **Amaç:** Ham skorları çok sınıflı olasılıklara dönüştürmek
- **Kullanım:** Çok sınıflı sınıflandırma çıktı katmanı
- **İlgili Terimler:** Classification, Cross-Entropy Loss

#### Optimization (Optimizasyon)

**6. Gradient Descent Update Rule**
```
θₙₑw = θₒₗd - α∇J(θ)
```
- **Amaç:** Parametreleri yinelemeli olarak güncelleyerek kayıp fonksiyonunu minimize etmek
- **Kullanım:** Tüm türevlenebilir model eğitimi
- **İlgili Terimler:** Backpropagation, Learning Rate

**7. Learning Rate Decay**
```
αₜ = α₀ / (1 + decay_rate × t)
```
- **Amaç:** Model parametrelerini ince ayarlamak için öğrenme oranını azaltmak
- **Kullanım:** Derin öğrenme eğitimi, SGD optimizasyonu
- **İlgili Terimler:** Learning Rate, Optimization, Training

#### Evaluation Metrics (Değerlendirme Metrikleri)

**8. Accuracy (Doğruluk)**
```
Accuracy = (TP + TN) / (TP + TN + FP + FN)
```
- **Amaç:** Tahminlerin genel doğruluğunu ölçmek
- **Kullanım:** Dengeli veri setleri için sınıflandırma
- **İlgili Terimler:** Classification, Precision, Recall

**9. Precision (Kesinlik)**
```
Precision = TP / (TP + FP)
```
- **Amaç:** Pozitif tahminlerin güvenilirliğini ölçmek
- **Kullanım:** Spam tespiti, tıbbi tanı, dolandırıcılık tespiti
- **İlgili Terimler:** Classification, Recall, F1 Score

**10. Recall (Duyarlılık)**
```
Recall = TP / (TP + FN)
```
- **Amaç:** Tüm pozitif örnekleri bulma yeteneğini ölçmek
- **Kullanım:** Kanser tespiti, arama motorları, bilgi erişimi
- **İlgili Terimler:** Classification, Precision, F1 Score

**11. F1 Score**
```
F1 = 2 × (Precision × Recall) / (Precision + Recall)
```
- **Amaç:** Precision ve recall'ı tek bir metrikte dengelemek
- **Kullanım:** Dengesiz sınıflandırma, model seçimi
- **İlgili Terimler:** Precision, Recall, Classification

**12. R-Squared (R²)**
```
R² = 1 - (SSres / SStot)
```
- **Amaç:** Regresyonda uyum iyiliğini ölçmek
- **Kullanım:** Lineer regresyon değerlendirme, model karşılaştırma
- **İlgili Terimler:** Regression, Variance, Model Evaluation

#### Regularization (Düzenleme)

**13. L1 Regularization (Lasso)**
```
L₁ = λ Σ|wᵢ|
```
- **Amaç:** Aşırı öğrenmeyi önlemek ve özellik seçimi yapmak
- **Kullanım:** Çok özellikli lineer regresyon, seyrek model oluşturma
- **İlgili Terimler:** Regularization, Feature Selection

**14. L2 Regularization (Ridge)**
```
L₂ = λ Σwᵢ²
```
- **Amaç:** Büyük ağırlıkları cezalandırarak aşırı öğrenmeyi önlemek
- **Kullanım:** Ridge regresyon, sinir ağı eğitimi
- **İlgili Terimler:** Regularization, Weight Decay

**15. Dropout**
```
p(keep) = 1 - dropout_rate
```
- **Amaç:** Topluluk etkisi yaratarak aşırı öğrenmeyi önlemek
- **Kullanım:** Derin sinir ağları, bilgisayarlı görü, NLP
- **İlgili Terimler:** Regularization, Neural Network

#### Similarity & Distance Metrics

**16. Euclidean Distance**
```
d(p,q) = √(Σ(pᵢ - qᵢ)²)
```
- **Amaç:** Veri noktaları arasındaki mesafeyi ölçmek
- **Kullanım:** K-means kümeleme, K-NN sınıflandırma
- **İlgili Terimler:** K-Nearest Neighbors, Clustering

**17. Cosine Similarity**
```
cos(θ) = (A·B) / (||A|| ||B||)
```
- **Amaç:** Büyüklük farklarını göz ardı ederek benzerliği ölçmek
- **Kullanım:** Doküman benzerliği, kelime gömme, öneri sistemleri
- **İlgili Terimler:** Vector, Similarity, NLP

#### Probability & Information Theory

**18. Bayes' Theorem**
```
P(A|B) = P(B|A)P(A) / P(B)
```
- **Amaç:** Yeni kanıtlarla olasılık tahminlerini güncellemek
- **Kullanım:** Spam filtreleme, tıbbi tanı, metin sınıflandırma
- **İlgili Terimler:** Probability, Naive Bayes

**19. Entropy**
```
H(X) = -Σ p(x) log₂ p(x)
```
- **Amaç:** Bilgi içeriğini ve belirsizliği ölçmek
- **Kullanım:** Karar ağacı bölme, özellik önemi
- **İlgili Terimler:** Information Gain, Decision Tree

**20. Information Gain**
```
IG(S,A) = H(S) - Σ(|Sᵥ|/|S|)H(Sᵥ)
```
- **Amaç:** Karar ağaçlarında bölme için en iyi özelliği seçmek
- **Kullanım:** ID3 algoritması, özellik seçimi
- **İlgili Terimler:** Decision Tree, Entropy

**21. Gini Impurity**
```
Gini = 1 - Σ pᵢ²
```
- **Amaç:** Karar ağaçlarında düğüm saflığını ölçmek
- **Kullanım:** Random Forest, CART
- **İlgili Terimler:** Decision Tree, Classification

#### Attention Mechanisms

**22. Attention Score**
```
score(q,k) = q·k / √dₖ
```
- **Amaç:** Sorgu ve anahtar arasındaki ilgiliyi hesaplamak
- **Kullanım:** BERT, GPT, makine çevirisi
- **İlgili Terimler:** Transformer, Attention Mechanism

### ⏱️ Algorithm Complexity Formülleri

**23. Linear Time Complexity**
```
T(n) = O(n)
```
- **Amaç:** Doğrusal zaman karmaşıklığını tanımlamak
- **Kullanım:** Lineer arama, tek döngü iterasyonu
- **İlgili Terimler:** Algorithm, Complexity

**24. Logarithmic Time Complexity**
```
T(n) = O(log n)
```
- **Amaç:** Son derece verimli algoritmaları tanımlamak
- **Kullanım:** İkili arama, dengeli ağaç işlemleri
- **İlgili Terimler:** Binary Search, Tree

**25. Confusion Matrix**
```
Total = TP + TN + FP + FN
```
- **Amaç:** Tahmin hata türlerini analiz etmek
- **Kullanım:** Model değerlendirme, hata analizi
- **İlgili Terimler:** Classification, Accuracy

## 🎓 Kullanım Rehberi

### Formül Penceresini Açma

1. Ana uygulamada **"📐 Formüller"** butonuna tıklayın
2. Formül referans penceresi açılır

### Formül Arama

- **Arama kutusu:** Formül adı, açıklama veya ilgili terimlerde ara
- **Kategori filtresi:** Belirli bir kategoriye göre filtrele
- **Liste:** Sol panelde formül listesi görünür

### Formül Detayları

Bir formül seçtiğinizde sağ panelde görünür:
- 📐 **Formül:** Matematiksel gösterim
- 📖 **Açıklama:** İngilizce ve Türkçe
- 🔤 **Değişkenler:** Her değişkenin anlamı
- 💼 **Kullanım Alanı:** Nerede kullanılır
- 🎯 **Amaç:** Formülün amacı
- 🔗 **İlgili Terimler:** Terim sözlüğündeki ilgili kavramlar
- 💡 **Kullanım Örnekleri:** Gerçek dünya uygulamaları

## 🔗 Terimlerle Bağlantı

Formüllerdeki "İlgili Terimler" bölümü, terim sözlüğündeki ilgili kavramları gösterir:

- **Neural Network** → Sinir ağları terimi
- **Regression** → Regresyon terimi
- **Classification** → Sınıflandırma terimi
- **Optimization** → Optimizasyon terimi

Bu terimleri ana uygulamada arayarak detaylı açıklamalarını görebilirsiniz.

## 📊 Formül Kategorileri

### AI & Machine Learning (22 formül)
- Loss Functions: 2 formül
- Activation Functions: 3 formül
- Optimization: 2 formül
- Evaluation Metrics: 6 formül
- Regularization: 3 formül
- Similarity Metrics: 2 formül
- Probability: 1 formül
- Information Theory: 3 formül

### Algorithms & Data Structures (3 formül)
- Time Complexity: 2 formül
- Distance Metrics: 1 formül

**Toplam: 25 Formül**

## 💡 İpuçları

1. **Model Eğitimi İçin:**
   - Kayıp fonksiyonları (MSE, Cross-Entropy)
   - Optimizasyon (Gradient Descent)
   - Düzenleme (L1, L2, Dropout)

2. **Model Değerlendirme İçin:**
   - Sınıflandırma: Accuracy, Precision, Recall, F1
   - Regresyon: MSE, R²

3. **Karar Ağaçları İçin:**
   - Entropy, Information Gain, Gini Impurity

4. **Transformer Modelleri İçin:**
   - Attention Score, Softmax, Cross-Entropy

## 🎯 Örnekler

### Örnek 1: Sınıflandırma Modeli Değerlendirme
```
TP = 80, TN = 90, FP = 10, FN = 20

Accuracy = (80+90)/(80+90+10+20) = 170/200 = 0.85
Precision = 80/(80+10) = 80/90 = 0.89
Recall = 80/(80+20) = 80/100 = 0.80
F1 = 2×(0.89×0.80)/(0.89+0.80) = 0.84
```

### Örnek 2: Gradient Descent Güncellemesi
```
θₒₗd = [1.5, 2.0]
α = 0.01
∇J(θ) = [0.5, -0.3]

θₙₑw = [1.5, 2.0] - 0.01×[0.5, -0.3]
θₙₑw = [1.495, 2.003]
```

### Örnek 3: Sigmoid Aktivasyonu
```
x = 2
σ(2) = 1/(1+e⁻²) = 1/(1+0.135) = 0.88
```

## 📚 Kaynaklar

Formüller endüstri standardı ve akademik kaynaklardan derlenmiştir:

- **Deep Learning** - Goodfellow, Bengio, Courville
- **Pattern Recognition and Machine Learning** - Bishop
- **The Elements of Statistical Learning** - Hastie, Tibshirani, Friedman
- **Introduction to Algorithms** - Cormen, Leiserson, Rivest, Stein
- **scikit-learn Documentation** - sklearn.org
- **PyTorch Documentation** - pytorch.org
- **TensorFlow Documentation** - tensorflow.org

## 🔄 Güncellemeler

Formül listesi düzenli olarak güncellenir. Yeni formüller eklendiğinde:
- Uygulamayı yeniden başlatın
- Formül penceresi otomatik olarak yeni formülleri yükler

---

**Not:** Bu formüller eğitim ve referans amaçlıdır. Pratik uygulamalarda kütüphane implementasyonlarını kullanmanız önerilir (NumPy, scikit-learn, PyTorch, TensorFlow).

**Geliştiren:** Kenan AY  
**Versiyon:** 1.2  
**Tarih:** 2026

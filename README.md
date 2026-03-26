# 📡 Iterative K-Means Clustering on MapReduce (Hadoop Streaming) - MapReduce Üzerinde İteratif K-Means Kümeleme
This repository demonstrates the implementation of the K-Means Clustering algorithm using the MapReduce programming model on a distributed Hadoop cluster.
Instead of using high-level libraries like Mahout or Spark, this project focuses on the core logic of MapReduce (Mapper and Reducer) using Python and Hadoop
Streaming API.

Bu depo, K-Means Kümeleme algoritmasının dağıtık bir Hadoop kümesi üzerinde MapReduce programlama modeli kullanılarak gerçekleştirilmesini gösterir. 
Mahout veya Spark gibi üst düzey kütüphaneler kullanmak yerine, bu proje Python ve Hadoop Streaming API kullanarak MapReduce'un temel mantığına (Mapper ve Reducer) 
odaklanmaktadır.

## 🚀 Project Overview / Projeye Genel Bakış
K-Means is an iterative algorithm that is traditionally challenging to implement in a strict MapReduce model because MapReduce is inherently linear. 
This project solves this by using a manual feedback loop where the output of the Reducer (new centroids) is fed back into the next MapReduce job as a 
configuration file.

K-Means, MapReduce modeli için geleneksel olarak zorlayıcı olan iteratif bir algoritmadır; çünkü MapReduce doğası gereği doğrusal (lineer) çalışır.
Bu proje, Reducer çıktısının (yeni merkezler) bir sonraki MapReduce işine yapılandırma dosyası olarak geri beslendiği manuel bir geri bildirim döngüsü 
kullanarak bu sorunu çözer.

### Key Features / Temel Özellikler:
● **Custom Mapper:** Calculates Euclidean distance and assigns points to the nearest cluster.

● **Özel Mapper:** Öklid mesafesini hesaplar ve noktaları en yakın kümeye atar.

● **Custom Reducer:** Aggregates points and computes new centroids using the mean.

● **Özel Reducer:** Noktaları birleştirir ve ortalamayı kullanarak yeni merkezleri hesaplar.

● **Dockerized Environment:** A fully functional Hadoop 3.2.1 cluster running on Docker.

● **Dockerize Edilmiş Ortam:** Docker üzerinde çalışan tam fonksiyonel Hadoop 3.2.1 kümesi.

## 🛠️ Tech Stack / Kullanılan Teknolojiler
● **Hadoop 3.2.1** (Namenode, Datanode)

● **Python 3.x** (Mapper & Reducer scripts)

● **Docker & Docker-Compose**

● **HDFS** (Hadoop Distributed File System)

## 📁 File Structure / Dosya Yapısı
- **mapper.py:** Assigns points to centroids. / Noktaları merkezlere atar.
- **reducer.py:** Calculates new centroids. / Yeni merkezleri hesaplar.
- **generate_data.py:** Creates data.csv and initial centroids. / Veri ve başlangıç merkezlerini oluşturur.
- **docker-compose.yml:** Hadoop infrastructure. / Hadoop altyapısı.

## ⚙️ How to Run / Nasıl Çalıştırılır?
1. Start the Cluster
   ```
   docker-compose up -d
   ```
2. Generate Data
   ```
   python3 generate_data.py
   ```
3. Run MapReduce Job
   ```
   docker exec -it namenode hadoop jar /opt/hadoop-3.2.1/share/hadoop/tools/lib/hadoop-streaming-3.2.1.jar \
   -file /app/mapper.py -mapper "python3 mapper.py" \
   -file /app/reducer.py -reducer "python3 reducer.py" \
   -file /app/centroids.txt \
   -input /input/data.csv -output /output_1
   ```
4. Iteration: Copy output to centroids.txt and re-run.

## 📊 Results / Sonuçlar
After 3 iterations, the centroids converged from their initial positions to the dense centers of the data clusters.

3 iterasyon sonunda, merkez noktaları başlangıç konumlarından veri kümelerinin yoğunlaştığı merkezlere doğru yakınsamıştır.

#### Final Centroids:
- 41.81, 71.94
- 51.71, 44.98
- 103.27, 44.98

## 📝 Conclusion / Sonuç
This project proves that distributed data processing models like MapReduce are powerful enough to handle machine learning tasks when the iterative logic is 
managed correctly.

Bu proje, iteratif mantık doğru yönetildiğinde MapReduce gibi dağıtık veri işleme modellerinin makine öğrenmesi görevlerini yerine getirebilecek kadar güçlü 
olduğunu kanıtlamaktadır.

<img width="980" height="133" alt="Screenshot_12" src="https://github.com/user-attachments/assets/83ac74fa-3bb6-44e9-ad47-d1824f32c094" />

<img width="880" height="112" alt="Screenshot_13" src="https://github.com/user-attachments/assets/ae1b6851-9e9a-425c-8323-6ba67a6a1b3f" />

<img width="982" height="115" alt="Screenshot_15" src="https://github.com/user-attachments/assets/6d38eeac-7bce-4094-b041-1cf3d121c919" />

<img width="1260" height="138" alt="Screenshot_11" src="https://github.com/user-attachments/assets/286424e3-3940-46c7-bca9-bf4419d46126" />

<img width="1268" height="133" alt="Screenshot_16" src="https://github.com/user-attachments/assets/2ac86792-3363-4996-a3c5-309fcfb5896d" />

<img width="1251" height="137" alt="Screenshot_18" src="https://github.com/user-attachments/assets/7480b193-be99-433e-a0b1-a18bdf2f80d8" />

<img width="904" height="142" alt="Screenshot_19" src="https://github.com/user-attachments/assets/ada290ac-a41d-46c9-ab13-9014206d37a5" />



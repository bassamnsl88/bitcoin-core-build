# التحقق وإعادة البناء

1. نزّل ملف `SHA256SUMS-vX.Y.Z.txt` من artifact الخاص بتشغيل CI.
2. انسخ الملف بجانب نسختَي `bitcoind` و`bitcoin-cli` المبنيتين.
3. من مجلد الثنائيات، تحقق من البصمات:

   ```sh
   sha256sum -c SHA256SUMS-vX.Y.Z.txt
   ```

4. أو شغّل أداة المستودع من جذر المشروع:

   ```sh
   scripts/verify.sh /path/to/build/bin /path/to/SHA256SUMS-vX.Y.Z.txt
   ```

5. للتحقق من إصدار رسمي، نزّل `SHA256SUMS` وملف التوقيع من `https://bitcoincore.org/bin/bitcoin-core-X.Y.Z/`.
6. تحقّق من ملف الإصدار الرسمي في مجلد التنزيل باستخدام `sha256sum -c SHA256SUMS`.
   بصمات الملف الرسمي تخص ملفات الإصدار المنشورة، وليست بصمات ثنائيات هذا البناء.
7. لإعادة بناء الوسم نفسه، استخدم تعليمات التبعيات في `README.md` ثم:

   ```sh
   git clone --depth 1 --branch vX.Y.Z https://github.com/bitcoin/bitcoin.git
   cd bitcoin
   cmake -B build -DBUILD_GUI=OFF -DENABLE_WALLET=ON -DWITH_ZMQ=ON \
     -DENABLE_IPC=OFF -DBUILD_BENCH=OFF -DBUILD_FUZZ_BINARY=OFF
   cmake --build build -j"$(nproc)"
   ```

تطابق SHA-256 لا يثبت وحده سلامة مصدر البصمة أو قابلية إعادة الإنتاج bit-for-bit.

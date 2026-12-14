LumiBOT V1
==========

LumiBOT V1 là board robot giáo dục dùng vi điều khiển **ESP32**. Bo mạch tích
hợp sẵn mạch cầu H cho hai động cơ DC, các chip mở rộng I2C và các cổng kết
nối, nên chỉ cần một thư viện Arduino là điều khiển được toàn bộ robot.

Thư viện ``LumiBot`` gói phần cứng thành năm khối lệnh:

* ``DriverTrain`` – điều khiển hai động cơ.
* ``GPIO`` – đọc/ghi chân số mở rộng qua chip MCP23017.
* ``Servo`` – điều khiển servo qua chip PCA9685.
* ``PWM`` – điều khiển độ sáng PWM qua chip PCA9685.
* ``ADC`` – đọc giá trị analog qua chip ADS1115.

Phần cứng và sơ đồ chân
-----------------------

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Thành phần
     - Chi tiết
   * - Vi điều khiển
     - ESP32
   * - Động cơ
     - 2 động cơ DC qua mạch cầu H
   * - Mở rộng GPIO
     - MCP23017 tại địa chỉ I2C ``0x20``, 16 chân (0-15)
   * - Servo/PWM
     - PCA9685 tại địa chỉ I2C ``0x40``, 16 kênh (0-15)
   * - ADC
     - ADS1115 tại địa chỉ I2C ``0x49``, 4 kênh single-ended (0-3)

Các chân được thư viện khai báo trong ``LumiBot::Pins``:

.. list-table::
   :header-rows: 1
   :widths: 26 24 50

   * - Nhóm
     - Tên chân
     - Số chân
   * - Động cơ A
     - ``AIN1`` / ``AIN2`` / ``PWMA``
     - 4 / 5 / 9
   * - Động cơ B
     - ``BIN1`` / ``BIN2`` / ``PWMB``
     - 3 / 2 / 8
   * - I2C
     - ``SDA`` / ``SCL`` / ``INTA``
     - 6 / 7 / 10
   * - UART
     - ``TX`` / ``RX``
     - 21 / 20

Cài đặt thư viện
----------------

#. Mở Arduino IDE.
#. Tải thư viện ``LumiBot`` về dạng file ``.zip`` (hoặc nén thư mục thư viện
   lại).
#. Vào ``Sketch > Include Library > Add .ZIP Library...`` và chọn file zip.
#. Kiểm tra trong ``Sketch > Include Library`` thấy ``LumiBot`` xuất hiện là
   được.

Cài thư viện phụ thuộc
~~~~~~~~~~~~~~~~~~~~~~

Cài bằng ZIP **không** tự cài các thư viện phụ thuộc. Mở
``Tools > Manage Libraries...``, tìm và bấm Install cho từng thư viện sau:

* Adafruit MCP23017 Arduino Library
* Adafruit PWM Servo Driver Library
* Adafruit ADS1X15
* Adafruit BusIO
* Wire (thường có sẵn trong Arduino core, không cần cài thêm)

Khối lệnh DriverTrain
---------------------

Điều khiển hai động cơ DC. Tốc độ nhận giá trị trong khoảng **-255 đến 255**
với các hàm điều khiển từng bánh; các hàm đi theo hướng có tham số ``speed``
mặc định là 255.

.. list-table::
   :header-rows: 1
   :widths: 42 58

   * - Lệnh
     - Tác dụng
   * - ``init()``
     - Khởi tạo các chân động cơ và dừng động cơ.
   * - ``update()``
     - Xử lý hẹn giờ cho ``leftMotorTime`` / ``rightMotorTime``. Gọi trong
       ``loop()``.
   * - ``forward(speed = 255)``
     - Chạy tới.
   * - ``backward(speed = 255)``
     - Chạy lùi.
   * - ``turnLeft(speed = 255)``
     - Rẽ trái (bánh trái lùi, bánh phải tiến).
   * - ``turnRight(speed = 255)``
     - Rẽ phải (bánh trái tiến, bánh phải lùi).
   * - ``stop()``
     - Dừng cả hai động cơ.
   * - ``leftMotor(speed)``
     - Điều khiển riêng bánh trái; ``speed`` âm để quay ngược.
   * - ``rightMotor(speed)``
     - Điều khiển riêng bánh phải; ``speed`` âm để quay ngược.
   * - ``drive(leftSpeed, rightSpeed)``
     - Điều khiển hai bánh với tốc độ khác nhau.
   * - ``leftMotorTime(speed, timeMs)``
     - Cho bánh trái chạy rồi tự dừng sau ``timeMs`` mili-giây.
   * - ``rightMotorTime(speed, timeMs)``
     - Cho bánh phải chạy rồi tự dừng sau ``timeMs`` mili-giây.
   * - ``leftBusy()`` / ``rightBusy()``
     - Trả về ``true`` nếu bánh tương ứng còn đang chạy theo hẹn giờ.

.. note::

   ``leftMotorTime`` và ``rightMotorTime`` chỉ tự dừng khi bạn gọi
   ``update()`` đều đặn trong ``loop()``.

Ví dụ điều khiển động cơ:

.. code-block:: cpp

   #include <LumiBot.h>

   LumiBot::DriverTrain motors;

   void setup() {
       motors.init();
   }

   void loop() {
       motors.update();

       motors.forward(180);
       delay(2000);

       motors.stop();
       delay(1000);

       motors.backward(180);
       delay(2000);

       motors.stop();
       delay(1000);
   }

Khối lệnh GPIO
--------------

Đọc/ghi 16 chân số (0-15) qua chip MCP23017. Các lệnh là thao tác I2C nên
không cần gọi ``update()``.

.. list-table::
   :header-rows: 1
   :widths: 46 54

   * - Lệnh
     - Tác dụng
   * - ``init()``
     - Khởi tạo MCP23017. Trả về ``true`` nếu tìm thấy chip.
   * - ``pinMode(pin, mode)``
     - Đặt chế độ chân (``INPUT``, ``OUTPUT``, ``INPUT_PULLUP``).
   * - ``digitalWrite(pin, value)``
     - Ghi mức ``HIGH`` hoặc ``LOW`` ra chân.
   * - ``digitalRead(pin)``
     - Đọc mức logic của chân, trả về ``0`` hoặc ``1``.
   * - ``setPullUp(pin, enable)``
     - Bật/tắt điện trở kéo lên cho chân.
   * - ``enableInterrupt(pin, mode)``
     - Cấu hình ngắt cho chân theo ``mode``.
   * - ``readInterruptCapture()``
     - Đọc giá trị ngắt đã chốt.
   * - ``raw()``
     - Trả về đối tượng ``Adafruit_MCP23X17`` để dùng trực tiếp.

Ví dụ đọc nút nhấn và bật LED:

.. code-block:: cpp

   #include <LumiBot.h>

   LumiBot::GPIO io;

   void setup() {
       Serial.begin(115200);

       if (!io.init()) {
           Serial.println("MCP23017 not found");
           while (true) {}
       }

       io.pinMode(0, OUTPUT);
       io.pinMode(1, INPUT_PULLUP);
   }

   void loop() {
       io.digitalWrite(0, HIGH);
       Serial.print("IN1 = ");
       Serial.println(io.digitalRead(1));
       delay(1000);

       io.digitalWrite(0, LOW);
       Serial.print("IN1 = ");
       Serial.println(io.digitalRead(1));
       delay(1000);
   }

Khối lệnh Servo
---------------

Điều khiển servo qua PCA9685, tối đa 16 kênh. Góc servo nhận từ **0 đến 180**
độ. Tần số mặc định là 50 Hz.

.. list-table::
   :header-rows: 1
   :widths: 46 54

   * - Lệnh
     - Tác dụng
   * - ``init()``
     - Khởi tạo PCA9685 và đặt tần số. Trả về ``true`` nếu thành công.
   * - ``setFrequency(freq)``
     - Đặt tần số PWM cho servo.
   * - ``write(channel, angle)``
     - Quay servo ở ``channel`` tới ``angle`` (0-180 độ).
   * - ``raw()``
     - Trả về đối tượng ``Adafruit_PWMServoDriver`` để dùng trực tiếp.

Ví dụ quay servo:

.. code-block:: cpp

   #include <LumiBot.h>

   LumiBot::Servo servo;

   void setup() {
       Serial.begin(115200);

       if (!servo.init()) {
           Serial.println("PCA9685 not found");
           while (true) {}
       }

       servo.setFrequency(50.0f);
   }

   void loop() {
       for (int angle = 0; angle <= 180; angle += 20) {
           servo.write(0, angle);
           delay(100);
       }

       for (int angle = 180; angle >= 0; angle -= 20) {
           servo.write(0, angle);
           delay(100);
       }
   }

Khối lệnh PWM
-------------

Điều khiển độ sáng/PWM qua 16 kênh của PCA9685. Giá trị độ sáng nhận từ **0
đến 4095** (độ phân giải 12 bit). Tần số mặc định là 1000 Hz.

.. list-table::
   :header-rows: 1
   :widths: 46 54

   * - Lệnh
     - Tác dụng
   * - ``init()``
     - Khởi tạo PCA9685 và đặt tần số. Trả về ``true`` nếu thành công.
   * - ``setFrequency(freq)``
     - Đặt tần số PWM.
   * - ``write(channel, brightness)``
     - Đặt độ sáng kênh ``channel`` trong khoảng 0-4095.
   * - ``off(channel)``
     - Tắt kênh (độ sáng 0).
   * - ``allOff()``
     - Tắt tất cả kênh.
   * - ``sleep()`` / ``wake()``
     - Cho PCA9685 ngủ hoặc đánh thức.
   * - ``raw()``
     - Trả về đối tượng ``Adafruit_PWMServoDriver`` để dùng trực tiếp.

Ví dụ tăng giảm độ sáng:

.. code-block:: cpp

   #include <LumiBot.h>

   LumiBot::PWM pwm;

   void setup() {
       if (!pwm.init()) {
           while (true) {}
       }
   }

   void loop() {
       for (uint16_t b = 0; b <= 4095; b += 64) {
           pwm.write(0, b);
           delay(20);
       }
       for (int16_t b = 4095; b >= 0; b -= 64) {
           pwm.write(0, b);
           delay(20);
       }
   }

Khối lệnh ADC
-------------

Đọc 4 kênh analog (0-3) qua ADS1115. Hàm ``analogRead`` hoạt động giống
``analogRead`` của Arduino: khởi tạo một lần chuyển đổi, chờ hoàn tất rồi trả
về kết quả. Giá trị trả về là **phần trăm của điện áp tham chiếu 3.257 V**,
trong khoảng **0.00 đến 100.00**.

.. list-table::
   :header-rows: 1
   :widths: 46 54

   * - Lệnh
     - Tác dụng
   * - ``init()``
     - Khởi tạo ADS1115 và đặt độ lợi. Trả về ``true`` nếu tìm thấy chip.
   * - ``setGain(gain)``
     - Đặt độ lợi, ví dụ ``GAIN_ONE``.
   * - ``setDataRate(rate)``
     - Đặt tốc độ lấy mẫu.
   * - ``analogRead(channel)``
     - Đọc kênh ``0-3``, trả về phần trăm (0.00-100.00).
   * - ``raw()``
     - Trả về đối tượng ``Adafruit_ADS1115`` để dùng trực tiếp.

Kênh ngoài phạm vi 0-3 trả về ``0.0``. Hàm ``analogRead`` là lệnh chặn
(blocking) cho đến khi có kết quả.

Ví dụ đọc kênh analog 0:

.. code-block:: cpp

   #include <LumiBot.h>

   LumiBot::ADC adc;

   void setup() {
       Serial.begin(115200);

       if (!adc.init()) {
           Serial.println("ADS1115 not found");
           while (true) {}
       }

       adc.setGain(GAIN_ONE);
   }

   void loop() {
       float value = adc.analogRead(0); // 0.00 - 100.00 (%)
       Serial.print("ADC0 = ");
       Serial.print(value, 2);
       Serial.println(" %");

       delay(500);
   }

Lưu ý khi dùng
--------------

* ``Servo`` và ``PWM`` cùng dùng chip PCA9685 nên chia sẻ 16 kênh (0-15).
  Hãy chọn kênh không trùng nhau cho servo và PWM.
* ``DriverTrain`` dùng chế độ chạy hẹn giờ cần gọi ``update()`` đều trong
  ``loop()``.
* Gọi ``init()`` cho mỗi khối lệnh bạn dùng và kiểm tra giá trị trả về với
  các khối lệnh trả về ``bool``.

Xem thêm tổng quan các bộ kit tại :doc:`overview`.

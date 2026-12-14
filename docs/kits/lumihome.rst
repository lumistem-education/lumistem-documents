LumiHome
========

LumiHome là board của bộ kit **nhà thông minh (SmartHome)** dùng vi điều khiển
**ESP32-S3**. Bo mạch tích hợp chip mở rộng GPIO, chip điều khiển servo/PWM và
hai chip ADC để đọc nhiều cảm biến analog.

Thư viện ``LumiHome`` gói phần cứng thành bốn khối lệnh:

* ``GPIO`` – đọc/ghi chân số mở rộng qua chip MCP23017.
* ``Servo`` – điều khiển servo qua chip PCA9685.
* ``PWM`` – điều khiển độ sáng/PWM qua chip PCA9685.
* ``ADC`` – đọc 8 kênh analog qua hai chip ADS1115.

LumiHome không có khối điều khiển động cơ DC như LumiBOT.

Phần cứng và sơ đồ chân
-----------------------

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Thành phần
     - Chi tiết
   * - Vi điều khiển
     - ESP32-S3
   * - Mở rộng GPIO
     - MCP23017 tại địa chỉ I2C ``0x20``, 16 chân (0-15)
   * - Servo/PWM
     - PCA9685 tại địa chỉ I2C ``0x40``, 16 kênh (0-15)
   * - ADC
     - 2 × ADS1115: ``0x49`` cho kênh 0-3 và ``0x48`` cho kênh 4-7

Các chân được thư viện khai báo trong ``LumiHome::Pins``:

.. list-table::
   :header-rows: 1
   :widths: 26 30 44

   * - Nhóm
     - Tên chân
     - Số chân
   * - I2C
     - ``SDA`` / ``SCL`` / ``INTA``
     - 6 / 7 / 4
   * - SPI
     - ``CS`` / ``MOSI`` / ``MISO`` / ``SCK``
     - 3 / 10 / 9 / 8
   * - UART
     - ``TX`` / ``RX``
     - 21 / 20

Cài đặt thư viện
----------------

#. Mở Arduino IDE.
#. Tải thư viện ``LumiHome`` về dạng file ``.zip`` (hoặc nén thư mục thư viện
   lại).
#. Vào ``Sketch > Include Library > Add .ZIP Library...`` và chọn file zip.
#. Kiểm tra trong ``Sketch > Include Library`` thấy ``LumiHome`` xuất hiện là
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

Ví dụ bật/tắt một thiết bị và đọc nút nhấn:

.. code-block:: cpp

   #include <LumiHome.h>

   LumiHome::GPIO gpio;

   void setup() {
       Serial.begin(115200);

       if (!gpio.init()) {
           Serial.println("GPIO init failed!");
           while (1) {}
       }

       gpio.pinMode(0, OUTPUT);       // chân 0: điều khiển thiết bị
       gpio.pinMode(1, INPUT_PULLUP); // chân 1: nút nhấn
   }

   void loop() {
       gpio.digitalWrite(0, HIGH);
       delay(500);
       gpio.digitalWrite(0, LOW);
       delay(500);

       uint8_t btn = gpio.digitalRead(1);
       Serial.print("Pin 1 state: ");
       Serial.println(btn);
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

   #include <LumiHome.h>

   LumiHome::Servo servo;

   void setup() {
       Serial.begin(115200);

       if (!servo.init()) {
           Serial.println("Servo init failed!");
           while (1) {}
       }
   }

   void loop() {
       for (float angle = 0; angle <= 180; angle += 5) {
           servo.write(0, angle);
           delay(30);
       }
       for (float angle = 180; angle >= 0; angle -= 5) {
           servo.write(0, angle);
           delay(30);
       }
       delay(500);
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

   #include <LumiHome.h>

   LumiHome::PWM pwm;

   void setup() {
       Serial.begin(115200);

       if (!pwm.init()) {
           Serial.println("PWM init failed!");
           while (1) {}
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

Đọc 8 kênh analog (0-7) qua hai chip ADS1115. Thư viện che giấu chi tiết hai
chip: bạn chỉ cần dùng dải kênh liên tục 0-7 và thư viện tự định tuyến tới
đúng chip vật lý.

.. list-table::
   :header-rows: 1
   :widths: 30 30 40

   * - Kênh
     - Chip
     - Header
   * - 0-3
     - ADS1115 U2 (``0x49``)
     - A0-A3
   * - 4-7
     - ADS1115 U9 (``0x48``)
     - A4-A7

Hàm ``analogRead`` khởi tạo một lần chuyển đổi, chờ hoàn tất rồi trả về kết
quả là **phần trăm của điện áp tham chiếu 3.257 V**, trong khoảng **0.00 đến
100.00**.

.. list-table::
   :header-rows: 1
   :widths: 46 54

   * - Lệnh
     - Tác dụng
   * - ``init()``
     - Khởi tạo cả hai ADS1115. Trả về ``true`` nếu cả hai đều sẵn sàng.
   * - ``setGain(gain)``
     - Đặt độ lợi cho cả hai chip, ví dụ ``GAIN_ONE``.
   * - ``setDataRate(rate)``
     - Đặt tốc độ lấy mẫu cho cả hai chip.
   * - ``analogRead(channel)``
     - Đọc kênh ``0-7``, trả về phần trăm (0.00-100.00).
   * - ``raw(channel)``
     - Trả về đối tượng ``Adafruit_ADS1115`` của chip phụ trách kênh đó.

Kênh ngoài phạm vi 0-7 trả về ``0.0``. Hàm ``analogRead`` là lệnh chặn
(blocking) cho đến khi có kết quả.

Ví dụ đọc lần lượt 8 kênh:

.. code-block:: cpp

   #include <LumiHome.h>

   LumiHome::ADC adc;

   void setup() {
       Serial.begin(115200);

       if (!adc.init()) {
           Serial.println("ADC init failed!");
           while (1) {}
       }
   }

   void loop() {
       for (uint8_t ch = 0; ch < 8; ch++) {
           float percent = adc.analogRead(ch);
           Serial.print("CH");
           Serial.print(ch);
           Serial.print(": ");
           Serial.print(percent);
           Serial.print("%   ");
       }

       Serial.println();
       delay(500);
   }

Lưu ý khi dùng
--------------

* ``Servo`` và ``PWM`` cùng dùng chip PCA9685 nên chia sẻ 16 kênh (0-15).
  Hãy chọn kênh không trùng nhau cho servo và PWM.
* ``init()`` của ``ADC`` trả về ``true`` khi **cả hai** chip ADS1115 đều khởi
  tạo thành công.
* Gọi ``init()`` cho mỗi khối lệnh bạn dùng và kiểm tra giá trị trả về với
  các khối lệnh trả về ``bool``.

Xem thêm tổng quan các bộ kit tại :doc:`overview`.

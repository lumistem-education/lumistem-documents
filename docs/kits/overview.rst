Bộ kit học tập
==============

LumiSTEM cung cấp các bộ kit học tập có thể lập trình bằng Arduino và bằng
khối lệnh trong LumiSTEM Blockly. Mỗi bộ kit đi kèm một thư viện Arduino
đóng gói phần cứng thành các *khối lệnh* (nhóm lệnh) dễ dùng, giúp học sinh
điều khiển thiết bị mà không cần thao tác trực tiếp với từng thanh ghi.

Hiện có hai bộ kit với thư viện Arduino trong kho ``lumi-arduino-lib``:

* :doc:`LumiBOT V1 <lumibot>` – robot hai bánh, điều khiển động cơ, servo,
  PWM và đọc cảm biến analog.
* :doc:`LumiHome <lumihome>` – bộ kit nhà thông minh (SmartHome), điều khiển
  thiết bị qua GPIO, servo, PWM và đọc 8 kênh analog.

So sánh nhanh
-------------

.. list-table::
   :header-rows: 1
   :widths: 22 39 39

   * - Đặc điểm
     - LumiBOT V1
     - LumiHome
   * - Loại kit
     - Robot di động hai động cơ
     - Nhà thông minh (SmartHome)
   * - Vi điều khiển
     - ESP32
     - ESP32-S3
   * - Động cơ DC
     - 2 động cơ qua cầu H
     - Không có
   * - Mở rộng GPIO
     - MCP23017 (địa chỉ ``0x20``), 16 chân
     - MCP23017 (địa chỉ ``0x20``), 16 chân
   * - Servo và PWM
     - PCA9685 (địa chỉ ``0x40``), 16 kênh
     - PCA9685 (địa chỉ ``0x40``), 16 kênh
   * - ADC
     - 1 × ADS1115 (địa chỉ ``0x49``), 4 kênh
     - 2 × ADS1115 (``0x48`` và ``0x49``), 8 kênh
   * - Thư viện
     - ``LumiBot.h``
     - ``LumiHome.h``

Khối lệnh dùng chung
--------------------

Hai bộ kit cùng dùng các chip mở rộng I2C, nên phần lớn khối lệnh có chung
cách gọi. Sự khác biệt chính nằm ở số kênh ADC và việc LumiBOT có thêm khối
điều khiển động cơ.

.. list-table::
   :header-rows: 1
   :widths: 22 26 26 26

   * - Khối lệnh
     - Chức năng
     - LumiBOT V1
     - LumiHome
   * - ``DriverTrain``
     - Điều khiển 2 động cơ DC
     - Có
     - Không có
   * - ``GPIO``
     - Đọc/ghi chân số qua MCP23017
     - Có
     - Có
   * - ``Servo``
     - Điều khiển servo qua PCA9685
     - Có
     - Có
   * - ``PWM``
     - Điều khiển độ sáng/PWM qua PCA9685
     - Có
     - Có
   * - ``ADC``
     - Đọc analog qua ADS1115
     - Có (4 kênh)
     - Có (8 kênh)

Chuẩn bị chung
--------------

Cả hai thư viện đều có chung các yêu cầu sau:

* Cài **Arduino IDE** và gói hỗ trợ bo mạch **ESP32**.
* Cài thư viện của kit cùng các thư viện phụ thuộc của Adafruit (xem trang
  cài đặt của từng kit).
* Gọi hàm ``init()`` cho từng khối lệnh trong ``setup()`` và kiểm tra giá trị
  trả về khi khối lệnh đó có trả về ``bool``.
* Gọi ``update()`` trong ``loop()`` với các khối lệnh có xử lý theo thời gian
  (``DriverTrain`` khi dùng chế độ chạy hẹn giờ).

Bước tiếp theo
--------------

Chọn bộ kit bạn đang dùng để xem sơ đồ chân, hướng dẫn cài đặt và cách dùng
từng khối lệnh:

* :doc:`LumiBOT V1 <lumibot>`
* :doc:`LumiHome <lumihome>`

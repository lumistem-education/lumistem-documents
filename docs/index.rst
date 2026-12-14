Tài liệu LumiSTEM
=================

Hướng dẫn sử dụng các bộ kit học tập, Kitchen, Blockly và Services dành cho
khách chưa đăng nhập. Bắt đầu với :doc:`getting-started/quickstart` hoặc chọn
một phần tài liệu bên dưới.

Bộ kit học tập
--------------

Mỗi bộ kit đi kèm thư viện Arduino gói phần cứng thành các khối lệnh để lập
trình robot và thiết bị nhà thông minh.

* :doc:`Tổng quan bộ kit <kits/overview>`: so sánh các kit và phần cứng chung.
* :doc:`LumiBOT V1 <kits/lumibot>`: robot hai bánh, điều khiển động cơ, servo,
  PWM và ADC.
* :doc:`LumiHome <kits/lumihome>`: bộ kit nhà thông minh, điều khiển GPIO,
  servo, PWM và đọc 8 kênh analog.

Mở công cụ
-----------

* `LumiSTEM Việt Nam <https://lumistem.org/>`_: khám phá nền tảng và các bộ kit STEM.
* `LumiSTEM Kitchen <https://demo.maker.lumistem.org/>`_: thiết kế khối lệnh và bo mạch.
* `LumiSTEM Blockly Studio <https://demo.blockly.lumistem.org/>`_: lập trình kéo thả trên trình duyệt.

Bộ phần mềm
-----------

* :doc:`LumiSTEM Kitchen <kitchen/overview>`: tạo khối lệnh, cấu hình bo mạch
  và lưu tài nguyên dưới dạng JSON.
* :doc:`LumiSTEM Blockly <blockly/overview>`: lập trình kéo thả, lưu dự án
  và chuẩn bị chương trình cho thiết bị.
* :doc:`LumiSTEM Services <services/overview>`: tìm hiểu các dịch vụ và
  kết nối Connector local để biên dịch, nạp chương trình.

Lộ trình sử dụng
----------------

#. Chuẩn bị trình duyệt và một thư mục lưu dự án.
#. Chọn bộ kit đang dùng và cài thư viện Arduino theo hướng dẫn của kit.
#. Tạo tài nguyên riêng bằng Kitchen nếu cần.
#. Lập trình bằng các khối lệnh trong Blockly.
#. Kết nối dịch vụ local để đưa chương trình lên bo mạch.

Bạn có thể bắt đầu trực tiếp với Blockly bằng các khối lệnh có sẵn.
Kitchen là bước tùy chọn khi cần khối lệnh hoặc cấu hình bo mạch riêng.

.. note::

   Tải file JSON về máy sau khi chỉnh sửa. File Kitchen và file dự án
   Blockly có cấu trúc khác nhau, cần được mở bằng đúng công cụ.
   Xem :doc:`getting-started/guest` để biết các giới hạn của chế độ khách.

Trợ giúp
--------

Sử dụng ô tìm kiếm của tài liệu hoặc xem :doc:`troubleshooting` khi gặp
vấn đề với file dự án hoặc kết nối thiết bị.

.. toctree::
   :hidden:
   :maxdepth: 1
   :caption: BẮT ĐẦU

   getting-started/quickstart
   getting-started/guest

.. toctree::
   :hidden:
   :maxdepth: 1
   :caption: BỘ KIT HỌC TẬP

   kits/overview
   kits/lumibot
   kits/lumihome

.. toctree::
   :hidden:
   :maxdepth: 1
   :caption: LUMISTEM KITCHEN

   kitchen/overview
   kitchen/blocks
   kitchen/boards

.. toctree::
   :hidden:
   :maxdepth: 1
   :caption: LUMISTEM BLOCKLY

   blockly/overview
   blockly/projects
   blockly/upload

.. toctree::
   :hidden:
   :maxdepth: 1
   :caption: LUMISTEM SERVICES

   services/overview
   services/local-connector

.. toctree::
   :hidden:
   :maxdepth: 1
   :caption: TRỢ GIÚP

   troubleshooting

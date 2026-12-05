# مكتبة stockfish للغة APL

مكتبة stockfish للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `stockfish`.

## التثبيت

```
عمار مكتبة تحميل stockfish
```

أو من داخل مشروعك:

```apl
استورد stockfish
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `stockfish`، فلازم تكون متسطبة:

```
pip install stockfish
```

## الكلمات اللي بتضيفها

**51 عنصراً عربياً** (الدوال: 51، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ستوكفيش_أنواع_ستوكفيش_استثناء` | `stockfish.types.StockfishException` | دالة |
| `ستوكفيش_أنواع_ستوكفيش_باراميتيرس` | `stockfish.types.StockfishParameters` | دالة |
| `ستوكفيش_أنواع_ستوكفيش_باراميتيرس_إلى_قاموس` | `stockfish.types.StockfishParameters.to_dict` | دالة |
| `ستوكفيش_أنواع_ستوكفيش_باراميتيرس_حدّث` | `stockfish.types.StockfishParameters.update` | دالة |
| `ستوكفيش_أنواع_ستوكفيش_فيرسيون` | `stockfish.types.StockfishVersion` | دالة |
| `ستوكفيش_أنواع_موف_يفالواتيون` | `stockfish.types.MoveEvaluation` | دالة |
| `ستوكفيش_أنواع_موف_يفالواتيون_إلى_قاموس` | `stockfish.types.MoveEvaluation.to_dict` | دالة |
| `ستوكفيش_موديلس_ستوكفيش` | `stockfish.models.Stockfish` | دالة |
| `ستوكفيش_موديلس_ستوكفيش_بينتشمارك` | `stockfish.models.Stockfish.benchmark` | دالة |
| `ستوكفيش_موديلس_ستوكفيش_جلب_باراميتيرس` | `stockfish.models.Stockfish.get_parameters` | دالة |
| `ستوكفيش_موديلس_ستوكفيش_جلب_بورد_فيسوال` | `stockfish.models.Stockfish.get_board_visual` | دالة |
| `ستوكفيش_موديلس_ستوكفيش_جلب_بيرفت` | `stockfish.models.Stockfish.get_perft` | دالة |
| `ستوكفيش_موديلس_ستوكفيش_جلب_بيست_موف` | `stockfish.models.Stockfish.get_best_move` | دالة |
| `ستوكفيش_موديلس_ستوكفيش_جلب_بيست_موف_وقت` | `stockfish.models.Stockfish.get_best_move_time` | دالة |
| `ستوكفيش_موديلس_ستوكفيش_جلب_توب_موفيس` | `stockfish.models.Stockfish.get_top_moves` | دالة |
| `ستوكفيش_موديلس_ستوكفيش_جلب_تورن_بيرسبيكتيف` | `stockfish.models.Stockfish.get_turn_perspective` | دالة |
| `ستوكفيش_موديلس_ستوكفيش_جلب_ديبث` | `stockfish.models.Stockfish.get_depth` | دالة |
| `ستوكفيش_موديلس_ستوكفيش_جلب_ستاتيك_يفال` | `stockfish.models.Stockfish.get_static_eval` | دالة |
| `ستوكفيش_موديلس_ستوكفيش_جلب_ستوكفيش_باتش_فيرسيون` | `stockfish.models.Stockfish.get_stockfish_patch_version` | دالة |
| `ستوكفيش_موديلس_ستوكفيش_جلب_ستوكفيش_شا_فيرسيون` | `stockfish.models.Stockfish.get_stockfish_sha_version` | دالة |
| `ستوكفيش_موديلس_ستوكفيش_جلب_ستوكفيش_ماجور_فيرسيون` | `stockfish.models.Stockfish.get_stockfish_major_version` | دالة |
| `ستوكفيش_موديلس_ستوكفيش_جلب_ستوكفيش_ماجور_مينور_فيرسيون` | `stockfish.models.Stockfish.get_stockfish_major_minor_version` | دالة |
| `ستوكفيش_موديلس_ستوكفيش_جلب_ستوكفيش_مينور_فيرسيون` | `stockfish.models.Stockfish.get_stockfish_minor_version` | دالة |
| `ستوكفيش_موديلس_ستوكفيش_جلب_فين_بوسيتيون` | `stockfish.models.Stockfish.get_fen_position` | دالة |
| `ستوكفيش_موديلس_ستوكفيش_جلب_نوم_نوديس` | `stockfish.models.Stockfish.get_num_nodes` | دالة |
| `ستوكفيش_موديلس_ستوكفيش_جلب_ودل_إحصاءات` | `stockfish.models.Stockfish.get_wdl_stats` | دالة |
| `ستوكفيش_موديلس_ستوكفيش_جلب_وهات_هل_عند_سكوار` | `stockfish.models.Stockfish.get_what_is_on_square` | دالة |
| `ستوكفيش_موديلس_ستوكفيش_جلب_يفالواتيون` | `stockfish.models.Stockfish.get_evaluation` | دالة |
| `ستوكفيش_موديلس_ستوكفيش_جلب_ينجين_باراميتيرس` | `stockfish.models.Stockfish.get_engine_parameters` | دالة |
| `ستوكفيش_موديلس_ستوكفيش_حدّث_ينجين_باراميتيرس` | `stockfish.models.Stockfish.update_engine_parameters` | دالة |
| `ستوكفيش_موديلس_ستوكفيش_دويس_كورينت_ينجين_فيرسيون_هاف_ودل_خيار` | `stockfish.models.Stockfish.does_current_engine_version_have_wdl_option` | دالة |
| `ستوكفيش_موديلس_ستوكفيش_راو_ستوكفيش_اوتبوت` | `stockfish.models.Stockfish.raw_stockfish_output` | دالة |
| `ستوكفيش_موديلس_ستوكفيش_ريسوم_فول_سترينجث` | `stockfish.models.Stockfish.resume_full_strength` | دالة |
| `ستوكفيش_موديلس_ستوكفيش_ريسيت_ينجين_باراميتيرس` | `stockfish.models.Stockfish.reset_engine_parameters` | دالة |
| `ستوكفيش_موديلس_ستوكفيش_سيند_كويت_كوماند` | `stockfish.models.Stockfish.send_quit_command` | دالة |
| `ستوكفيش_موديلس_ستوكفيش_سيند_وسينيوجام_كوماند` | `stockfish.models.Stockfish.send_ucinewgame_command` | دالة |
| `ستوكفيش_موديلس_ستوكفيش_ضبط_تورن_بيرسبيكتيف` | `stockfish.models.Stockfish.set_turn_perspective` | دالة |
| `ستوكفيش_موديلس_ستوكفيش_ضبط_ديبث` | `stockfish.models.Stockfish.set_depth` | دالة |
| `ستوكفيش_موديلس_ستوكفيش_ضبط_ديبوج_عرض` | `stockfish.models.Stockfish.set_debug_view` | دالة |
| `ستوكفيش_موديلس_ستوكفيش_ضبط_سكيل_ليفيل` | `stockfish.models.Stockfish.set_skill_level` | دالة |
| `ستوكفيش_موديلس_ستوكفيش_ضبط_فين_بوسيتيون` | `stockfish.models.Stockfish.set_fen_position` | دالة |
| `ستوكفيش_موديلس_ستوكفيش_ضبط_نوم_نوديس` | `stockfish.models.Stockfish.set_num_nodes` | دالة |
| `ستوكفيش_موديلس_ستوكفيش_ضبط_يلو_راتينج` | `stockfish.models.Stockfish.set_elo_rating` | دالة |
| `ستوكفيش_موديلس_ستوكفيش_فليب` | `stockfish.models.Stockfish.flip` | دالة |
| `ستوكفيش_موديلس_ستوكفيش_ماك_موفيس_فروم_بدء` | `stockfish.models.Stockfish.make_moves_from_start` | دالة |
| `ستوكفيش_موديلس_ستوكفيش_ماك_موفيس_فروم_كورينت_بوسيتيون` | `stockfish.models.Stockfish.make_moves_from_current_position` | دالة |
| `ستوكفيش_موديلس_ستوكفيش_معلومات` | `stockfish.models.Stockfish.info` | دالة |
| `ستوكفيش_موديلس_ستوكفيش_هل_ديفيلوبمينت_بويلد_من_ينجين` | `stockfish.models.Stockfish.is_development_build_of_engine` | دالة |
| `ستوكفيش_موديلس_ستوكفيش_هل_فين_فاليد` | `stockfish.models.Stockfish.is_fen_valid` | دالة |
| `ستوكفيش_موديلس_ستوكفيش_هل_موف_ليجال` | `stockfish.models.Stockfish.is_move_legal` | دالة |
| `ستوكفيش_موديلس_ستوكفيش_ويل_موف_بي_ا_كابتور` | `stockfish.models.Stockfish.will_move_be_a_capture` | دالة |

-- =========================
-- Post Types
-- =========================

INSERT INTO PostType (post_type) VALUES
('Lost'),
('Found');

-- =========================
-- Categories
-- =========================

INSERT INTO Category (category_text) VALUES
('Wallet'),
('Clothes'),
('Notebook'),
('Accessories'),
('ID Card'),
('Electronics'),
('Others');

-- =========================
-- Campus
-- =========================

INSERT INTO Campus (campus_name) VALUES
('Kyoto Ekimae Campus'),
('Hyakumanben Campus');

-- =========================
-- Buildings
-- =========================

INSERT INTO Building (building_name) VALUES
('Main Building'),
('South Building'),
('North Building');

-- =========================
-- Floors
-- =========================

INSERT INTO Floors (floor_name) VALUES
('1F'),
('2F'),
('3F'),
('4F'),
('5F'),
('Basement');

-- =========================
-- Rooms
-- =========================

INSERT INTO Rooms (room_name) VALUES
-- Floor 1
('101'), ('102'), ('103'), ('104'), ('105'), ('106'),
('107'), ('108'), ('109'), ('110'), ('111'), ('112'),

-- Floor 2
('201'), ('202'), ('203'), ('204'), ('205'), ('206'),
('207'), ('208'), ('209'), ('210'), ('211'), ('212'),

-- Floor 3
('301'), ('302'), ('303'), ('304'), ('305'), ('306'),
('307'), ('308'), ('309'), ('310'), ('311'), ('312'),

-- Floor 4
('401'), ('402'), ('403'), ('404'), ('405'), ('406'),
('407'), ('408'), ('409'), ('410'), ('411'), ('412'),

-- Floor 5
('501'), ('502'), ('503'), ('504'), ('505'), ('506'),
('507'), ('508'), ('509'), ('510'), ('511'), ('512'),

-- Special room
('Library');

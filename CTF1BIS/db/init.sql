CREATE TABLE products (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(80) NOT NULL,
    description VARCHAR(200) NOT NULL,
    category VARCHAR(30) NOT NULL,
    price DECIMAL(8,2) NOT NULL
);

INSERT INTO products (name, description, category, price) VALUES
('Switch 8 ports', 'Switch Gigabit non manageable', 'reseau', 24.90),
('Routeur Wi-Fi 6', 'Routeur double bande', 'reseau', 89.00),
('SSD 1 To', 'Disque SSD SATA', 'stockage', 79.90),
('Cle USB 64 Go', 'Cle USB 3.0', 'stockage', 9.90),
('Cable RJ45 2 m', 'Cable cat 6', 'accessoires', 4.50);

CREATE TABLE staff_accounts (
    id INT AUTO_INCREMENT PRIMARY KEY,
    login VARCHAR(50) NOT NULL,
    pwd_hash VARCHAR(64) NOT NULL
);

INSERT INTO staff_accounts (login, pwd_hash) VALUES
('jdupont', '5f4dcc3b5aa765d61d8327deb882cf99'),
('mmartin', '25d55ad283aa400af464c76d713c07ad');

CREATE TABLE zz_config_4f9a (
    cle VARCHAR(50) NOT NULL,
    valeur VARCHAR(200) NOT NULL
);

INSERT INTO zz_config_4f9a (cle, valeur) VALUES
('version', '2.4.1'),
('flag', 'CIEL{information_schema_vous_dit_tout}');

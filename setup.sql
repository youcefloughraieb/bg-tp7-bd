--  mysql -u root -p   → mot de passe : pass_root
-- Exo4 : créer la base de données (LDD : CREATE, voir slides 33, 37-39)
CREATE DATABASE db_persons;

-- Exo5 : lister les bases du SGBD (un SGBD gère plusieurs BD, voir slide 29)
SHOW DATABASES;
-- Sélectionner notre base
USE db_persons;
-- Exo6 : créer la table ( voir slides 34-35, 39)
-- id : clé primaire pour distinguer les lignes (voir slides 20-22)
CREATE TABLE person (
    id INT PRIMARY KEY,
    nom VARCHAR(20),
    prenom VARCHAR(20),
    points FLOAT
);
-- Exo7 : lister les tables de la base (voir slide 23)
SHOW TABLES;
-- Exo8 : lire le contenu de la table (LMD : SELECT, voir slides 41, 45-46)
SELECT * FROM person;
-- Exo9 : afficher la structure (schéma) de la table (voir slide 19)
DESCRIBE person;
-- Exo10 : CRUD (LMD, voir slides 41-46 et 111-113)
-- CREATE : insérer des lignes (voir slides 42, 46) - données du cours (slide 16)
INSERT INTO person (id, nom, prenom, points) VALUES (1, 'JOHN', 'DOE', 15);
INSERT INTO person (id, nom, prenom, points) VALUES (2, 'BOB', 'CARLTON', 9);
INSERT INTO person (id, nom, prenom, points) VALUES (3, 'RAYANE', 'SMITH', 13);
SELECT * FROM person;

-- UPDATE : modifier une ligne (voir slides 44, 46)
UPDATE person SET points=18 WHERE id=1;
SELECT * FROM person;
-- DELETE : supprimer une ligne (voir slides 43, 46)
DELETE FROM person WHERE id=3;
SELECT * FROM person;

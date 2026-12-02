CREATE DATABASE aula11_out2026;

USE bd_aula_out2026;

SYSTEM cls

CREATE TABLE tb_produtos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    produto VARCHAR(255),
    preco DECIMAL (10,2),
    vendidos INT 
    );

--  C:\Users\wanderley.luiz\Documents\Algoritmos\AULA_11\aula11 
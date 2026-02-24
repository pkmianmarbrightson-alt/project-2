create database work ;
use work;
create table workers (
  Id INT,
  Name VARCHAR(50),
  Marks INT
);
CREATE USER 'john'@'localhost' IDENTIFIED BY '1234';
GRANT INSERT, UPDATE ON work.workers TO 'john'@'localhost';


SELECT User, Host FROM mysql.user;


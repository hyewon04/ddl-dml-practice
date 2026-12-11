SELECT * FROM MEMBER;
delete from member;
commit;

-- 단건 삭제 sql
DELETE FROM member
WHERE user_id = :user_id;
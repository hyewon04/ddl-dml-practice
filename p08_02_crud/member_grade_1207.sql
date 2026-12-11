DROP INDEX PK_member;

/* 회원 */
DROP TABLE member 
	CASCADE CONSTRAINTS;

/* 회원 */
CREATE TABLE member (
	user_id VARCHAR2(30) NOT NULL, /* 사용자ID */
	name NVARCHAR2(19) NOT NULL, /* 이름 */
	password VARCHAR2(30), /* 비밀번호 */
	login NUMBER(8), /* 로그인 */
	recommend NUMBER(8), /* 추천 */
	grade NUMBER(2), /* 등급 */
	email VARCHAR2(320), /* 이메일 */
	reg_dt DATE DEFAULT SYSDATE /* 등록일 */
);

COMMENT ON TABLE member IS '회원';

COMMENT ON COLUMN member.user_id IS '사용자ID';

COMMENT ON COLUMN member.name IS '이름';

COMMENT ON COLUMN member.password IS '비밀번호';

COMMENT ON COLUMN member.login IS '로그인';

COMMENT ON COLUMN member.recommend IS '추천';

COMMENT ON COLUMN member.grade IS '등급';

COMMENT ON COLUMN member.email IS '이메일';

COMMENT ON COLUMN member.reg_dt IS '등록일';

CREATE UNIQUE INDEX PK_member
	ON member (
		user_id ASC
	);

ALTER TABLE member
	ADD
		CONSTRAINT PK_member
		PRIMARY KEY (
			user_id
		);
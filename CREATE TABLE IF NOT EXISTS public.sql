CREATE TABLE IF NOT EXISTS public.postse
(
    id integer NOT NULL DEFAULT nextval('postse_id_seq'::regclass),
    title character varying COLLATE pg_catalog."default" NOT NULL,
    content character varying COLLATE pg_catalog."default" NOT NULL,
    published boolean NOT NULL DEFAULT true,
    created_at timestamp with time zone NOT NULL DEFAULT now(),
    users_id integer NOT NULL,
    CONSTRAINT postse_pkey PRIMARY KEY (id),
    CONSTRAINT postse_users_id_fkey FOREIGN KEY (users_id)
        REFERENCES public."user" (id) MATCH SIMPLE
        ON UPDATE NO ACTION
        ON DELETE CASCADE
)

TABLESPACE pg_default;
SELECT * FROM postse;
ALTER TABLE public.postse
    OWNER to postgres;

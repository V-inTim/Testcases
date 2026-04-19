package com.example;

import com.fasterxml.jackson.annotation.JsonProperty;
import com.fasterxml.jackson.core.JsonProcessingException;
import com.fasterxml.jackson.databind.ObjectMapper;

import lombok.AllArgsConstructor;
import lombok.Data;

import java.io.IOException;
import java.net.URI;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.time.Duration;
import java.util.concurrent.Semaphore;
import java.util.concurrent.TimeUnit;
import java.util.Base64;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;


public class CrptApi {
    private final HttpClient httpClient;
    private final ObjectMapper objectMapper;
    private static final Logger log = LoggerFactory.getLogger(CrptApi.class);

    private final int requestLimit;
    private final Semaphore semaphore;
    private long lastResetTime;
    private final long timeWindowMillis;

    private String token;

    private final String URL = "https://ismp.crpt.ru/";

    @Data
    @AllArgsConstructor
    public static class CreateDocumentRequest {
        @JsonProperty("document_format")
        private String documentType;

        @JsonProperty("product_document")
        private String productDocument;

        private String signature;

        private String type;
    }
    @Data
    @AllArgsConstructor
    public static class CreateDocumentResponse {
        private String value;
    }

    @Data
    public static class ErrorResponse {
        @JsonProperty("error_code")
        private String errorCode;

        @JsonProperty("error_message")
        private String errorMessage;

        private String description;
    }

    public CrptApi(TimeUnit timeUnit, int requestLimit, String token) {
        this.httpClient = HttpClient.newBuilder()
                .connectTimeout(Duration.ofSeconds(10))
                .version(HttpClient.Version.HTTP_2).build();
        this.objectMapper = new ObjectMapper();

        this.semaphore = new Semaphore(requestLimit);
        this.timeWindowMillis = timeUnit.toMillis(1);
        this.lastResetTime = System.currentTimeMillis();
        this.requestLimit = requestLimit;

        this.token = token;
    }

    public synchronized String createDocument(Object document, String signature) {
        this.acquirePermission();
        CreateDocumentRequest requestBody = new CreateDocumentRequest(
                "MANUAL",
                this.convertDocumentToBase64(document),
                signature,
                "LP_INTRODUCE_GOODS"
        );
        HttpRequest request = HttpRequest.newBuilder()
                .uri(URI.create(URL + "/api/v3/lk/documents/create"))
                .header("Content-Type", "application/json")
                .header("Authorization", "Bearer " + this.token)
                .POST(this.convertObjectToRequestBody(requestBody))
                .build();

        try {
            HttpResponse<String> response = this.httpClient.send(
                    request, HttpResponse.BodyHandlers.ofString());

            return processResponse(response);

        } catch (IOException e) {
            log.error("Ошибка ввода-вывода при отправке запроса", e);
            throw new RuntimeException("Ошибка сети при отправке запроса", e);
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();
            log.error("Запрос был прерван", e);
            throw new RuntimeException("Запрос был прерван", e);
        }

    }

    private void acquirePermission() {
        long currentTime = System.currentTimeMillis();
        long timePassed = currentTime - lastResetTime;

        if (timePassed >= timeWindowMillis) {
            semaphore.drainPermits(); // Очищаем все разрешения
            semaphore.release(requestLimit); // Выдаем новые разрешения
            lastResetTime = currentTime;
        }

        try {
            if (!semaphore.tryAcquire(30, TimeUnit.SECONDS)) {
                throw new RuntimeException("Превышено время ожидания лимита запросов");
            }
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();
            throw new RuntimeException("Запрос был прерван во время ожидания", e);
        }
    }

    private String processResponse(HttpResponse<String> response) {
        int statusCode = response.statusCode();
        String responseBody = response.body();

        log.debug("Получен ответ: статус {}, тело: {}", statusCode, responseBody);

        if (statusCode == 200) {
            CreateDocumentResponse apiResponse = this.convertResponseBodyToObject(responseBody, CreateDocumentResponse.class);
            log.info("Документ успешно создан, ID: {}", apiResponse.getValue());
            return apiResponse.getValue();
        } else {
            ErrorResponse errorResponse = this.convertResponseBodyToObject(responseBody, ErrorResponse.class);
            log.error("Ошибка: {}", errorResponse.getErrorMessage());
            throw new RuntimeException("Ошибка: " + errorResponse.getErrorMessage());
        }
    }

    private String convertDocumentToBase64(Object document){
        try {
            String jsonString = objectMapper.writeValueAsString(document);
            log.debug("Документ преобразован в JSON: {}", jsonString);
            return Base64.getEncoder().encodeToString(jsonString.getBytes());
        } catch (JsonProcessingException e) {
            log.error("Ошибка преобразования документа в Base64", e);
            throw new RuntimeException("Ошибка преобразования документа", e);
        }
    }

    private HttpRequest.BodyPublisher convertObjectToRequestBody(CreateDocumentRequest body){
        try {
            String jsonString = objectMapper.writeValueAsString(body);
            log.debug("Тело запроса: {}", jsonString);
            return HttpRequest.BodyPublishers.ofString(jsonString);
        } catch (JsonProcessingException e) {
            log.error("Ошибка преобразования объекта в JSON", e);
            throw new RuntimeException("Ошибка формирования запроса", e);
        }
    }

    private <T> T convertResponseBodyToObject(String responseBody, Class<T> valueType) {
        try {
            return objectMapper.readValue(responseBody, valueType);
        } catch (JsonProcessingException e) {
            System.err.println("Ошибка парсинга ответа: " + responseBody + ", ошибка: " + e.getMessage());
            throw new RuntimeException("Ошибка обработки ответа от сервера", e);
        }
    }
}
